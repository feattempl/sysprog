import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


class ThreeLinkArm:
    """Плоский трёхзвенный манипулятор (RRR)."""

    def __init__(self, l1=1.0, l2=0.8, l3=0.6):
        self.l = np.array([l1, l2, l3], dtype=float)

    # ---------- Прямая кинематика ----------
    def forward_kinematics(self, q):
        """
        q = (theta1, theta2, theta3) — относительные углы в шарнирах, рад.
        Возвращает: позиции шарниров (Nx2), положение схвата, ориентацию.
        """
        t1, t2, t3 = q
        T1 = t1
        T2 = t1 + t2
        T3 = t1 + t2 + t3
        angles = np.array([T1, T2, T3])
        l = self.l

        x = np.sum(l * np.cos(angles))
        y = np.sum(l * np.sin(angles))

        # координаты шарниров
        pts = np.zeros((4, 2))
        pts[1] = [l[0]*np.cos(T1), l[0]*np.sin(T1)]
        pts[2] = pts[1] + [l[1]*np.cos(T2), l[1]*np.sin(T2)]
        pts[3] = pts[2] + [l[2]*np.cos(T3), l[2]*np.sin(T3)]
        return pts, np.array([x, y]), T3

    # ---------- Матрица Якоби ----------
    def jacobian(self, q):
        """Якобиан положения схвата 2x3."""
        t1, t2, t3 = q
        T1 = t1
        T2 = t1 + t2
        T3 = t1 + t2 + t3
        l = self.l
        J = np.array([
            [-l[0]*np.sin(T1) - l[1]*np.sin(T2) - l[2]*np.sin(T3),
             -l[1]*np.sin(T2) - l[2]*np.sin(T3),
             -l[2]*np.sin(T3)],
            [ l[0]*np.cos(T1) + l[1]*np.cos(T2) + l[2]*np.cos(T3),
              l[1]*np.cos(T2) + l[2]*np.cos(T3),
              l[2]*np.cos(T3)]
        ])
        return J

    # ---------- Обратная кинематика (аналитическая) ----------
    def inverse_kinematics(self, target, phi_des, elbow_up=True):
        """
        target = (x, y), phi_des — желаемая ориентация схвата.
        Возвращает q = (t1, t2, t3) или None, если цель недостижима.
        Решение получается редукцией к двузвеннику (l1, l2) для точки
        W = target - l3 * [cos(phi), sin(phi)] — положение 2-го шарнира.
        """
        x, y = target
        l1, l2, l3 = self.l

        # положение запястья (шарнир между 2 и 3 звеном)
        wx = x - l3 * np.cos(phi_des)
        wy = y - l3 * np.sin(phi_des)

        r2 = wx**2 + wy**2
        cos_t2 = (r2 - l1**2 - l2**2) / (2 * l1 * l2)

        if abs(cos_t2) > 1.0 + 1e-9:
            return None  # недостижимо

        cos_t2 = np.clip(cos_t2, -1.0, 1.0)
        t2 = np.arccos(cos_t2)
        if not elbow_up:
            t2 = -t2

        # угол на запястье
        k1 = l1 + l2 * np.cos(t2)
        k2 = l2 * np.sin(t2)
        t1 = np.arctan2(wy, wx) - np.arctan2(k2, k1)

        t3 = phi_des - t1 - t2
        # нормируем к (-pi, pi]
        t3 = (t3 + np.pi) % (2 * np.pi) - np.pi
        return np.array([t1, t2, t3])

    # ---------- Проверка сингулярностей ----------
    def manipulability(self, q):
        """sqrt(det(J J^T)) — мера близости к сингулярности."""
        J = self.jacobian(q)
        return np.sqrt(np.linalg.det(J @ J.T))


# ===================== ДЕМОНСТРАЦИЯ =====================
if __name__ == "__main__":
    arm = ThreeLinkArm(l1=1.0, l2=0.8, l3=0.6)

    # --- Проверка прямой и обратной кинематики ---
    q_test = np.array([0.4, 0.9, -0.6])
    pts, ee, phi = arm.forward_kinematics(q_test)
    print("Прямая кинематика:")
    print("  шарниры:\n", pts)
    print("  схват:", ee, " ориентация:", phi)

    q_rev = arm.inverse_kinematics(ee, phi)
    print("\nОбратная кинематика (восстановление углов):")
    print("  q_original :", np.round(q_test, 4))
    print("  q_restored :", np.round(q_rev, 4))
    print("  ошибка:", np.linalg.norm(arm.forward_kinematics(q_rev)[1] - ee))

    # --- Якобиан и манипулятивность ---
    J = arm.jacobian(q_test)
    print("\nЯкобиан:\n", np.round(J, 3))
    print("Манипулятивность:", round(arm.manipulability(q_test), 4))

    # --- Анимация ---
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect('equal')
    Lmax = arm.l.sum() * 1.05
    ax.set_xlim(-Lmax, Lmax)
    ax.set_ylim(-Lmax, Lmax)
    ax.grid(True)
    ax.set_title("Трёхзвенный манипулятор")

    line, = ax.plot([], [], 'o-', lw=3, color='tab:blue', markersize=8)
    ee_dot, = ax.plot([], [], 'ro', markersize=10, label='схват')
    target_dot, = ax.plot([], [], 'gx', markersize=12, label='цель')
    ax.legend(loc='upper right')
    txt = ax.text(0.02, 0.98, "", transform=ax.transAxes, va='top', fontsize=9)

    # Траектория схвата: окружность
    N = 240
    t = np.linspace(0, 2 * np.pi, N)
    R = 1.6
    traj_x = R * np.cos(t)
    traj_y = R * np.sin(t)
    traj_phi = t + np.pi / 2  # схват "смотрит" по нормали

    def init():
        line.set_data([], [])
        ee_dot.set_data([], [])
        target_dot.set_data([], [])
        txt.set_text("")
        return line, ee_dot, target_dot, txt

    def update(i):
        target = (traj_x[i], traj_y[i])
        phi = traj_phi[i]
        q = arm.inverse_kinematics(target, phi, elbow_up=True)
        if q is None:
            return line, ee_dot, target_dot, txt
        pts, ee, _ = arm.forward_kinematics(q)
        line.set_data(pts[:, 0], pts[:, 1])
        ee_dot.set_data([ee[0]], [ee[1]])
        target_dot.set_data([target[0]], [target[1]])
        txt.set_text(f"θ = {np.round(np.degrees(q), 1)}°\n"
                     f"манипулятивность = {arm.manipulability(q):.3f}")
        return line, ee_dot, target_dot, txt

    anim = FuncAnimation(fig, update, frames=N, init_func=init,
                         interval=40, blit=False, repeat=True)
    plt.show()