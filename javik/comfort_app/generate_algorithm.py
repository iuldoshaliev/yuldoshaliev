import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, Polygon, Rectangle, Ellipse

def draw_terminator(ax, x, y, text, width=3.0, height=0.7):

    ellipse = Ellipse((x, y), width, height, facecolor='#D2DFFF',
                      edgecolor='#355CBD', linewidth=2)
    ax.add_patch(ellipse)
    ax.text(x, y, text, ha='center', va='center', fontsize=9, fontweight='bold')
    return x, y + height / 2

def draw_process(ax, x, y, text, width=3.5, height=0.9):

    rect = FancyBboxPatch((x - width / 2, y - height), width, height,
                          boxstyle="round,pad=0.02,rounding_size=0.08",
                          facecolor='#FFFFFF', edgecolor='#355CBD', linewidth=2)
    ax.add_patch(rect)
    ax.text(x, y - height / 2, text, ha='center', va='center', fontsize=9)
    return x, y - height

def draw_decision(ax, x, y, text, size=1.0):

    diamond = Polygon([
        [x, y + size],
        [x + size * 1.6, y],
        [x, y - size],
        [x - size * 1.6, y]
    ], facecolor='#FFFFFF', edgecolor='#355CBD', linewidth=2)
    ax.add_patch(diamond)
    ax.text(x, y, text, ha='center', va='center', fontsize=8, wrap=True)
    return x, y - size

def draw_arrow(ax, x1, y1, x2, y2, label=''):

    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))
    if label:
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        ax.text(mid_x + 0.15, mid_y, label, ha='left', va='center',
                fontsize=8, color='#555555')

def main():
    fig, ax = plt.subplots(figsize=(10, 14))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14)
    ax.axis('off')
    ax.set_title('Блок-схема алгоритма работы приложения «Комфорт»',
                 fontsize=14, fontweight='bold', color='#1a1a1a', pad=20)

    cx = 5.0
    y = 13.0

    draw_terminator(ax, cx, y, 'Начало работы приложения')
    draw_arrow(ax, cx, y - 0.35, cx, y - 1.0)
    y -= 1.0

    y = draw_process(ax, cx, y, 'Отображение главного меню\n(список продукции)')[1]
    draw_arrow(ax, cx, y, cx, y - 0.6)
    y -= 0.6

    y = draw_process(ax, cx, y, 'Пользователь выбирает действие:\nпоиск, сортировка, фильтр,\nавторизация, редактирование')[1]
    draw_arrow(ax, cx, y, cx, y - 0.6)
    y -= 0.6

    y = draw_decision(ax, cx, y, 'Пользователь\nавторизован?', size=0.7)[1]

    ax.plot([cx + 1.12, cx + 2.5], [y + 0.7, y + 0.7], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx + 2.5, y + 0.7), xytext=(cx + 1.12, y + 0.7),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))
    ax.text(cx + 1.8, y + 0.9, 'Нет', fontsize=8, color='#555555')

    ny = y + 0.7
    ny = draw_process(ax, cx + 2.5, ny, 'Переход на форму\nавторизации')[1]
    draw_arrow(ax, cx + 2.5, ny, cx + 2.5, ny - 0.5)
    ny -= 0.5
    ny = draw_process(ax, cx + 2.5, ny, 'Ввод логина и пароля')[1]
    draw_arrow(ax, cx + 2.5, ny, cx + 2.5, ny - 0.5)
    ny -= 0.5
    ny = draw_decision(ax, cx + 2.5, ny, 'Данные\nверны?', size=0.6)[1]
    ax.plot([cx + 2.5, cx + 2.5], [ny, ny - 0.5], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx + 2.5, ny - 0.5), xytext=(cx + 2.5, ny),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))
    ax.text(cx + 2.7, ny - 0.25, 'Да', fontsize=8, color='#555555')
    ax.plot([cx + 2.5, cx], [ny - 0.5, ny - 0.5], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx, ny - 0.5), xytext=(cx + 2.5, ny - 0.5),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))
    ax.plot([cx + 3.46, cx + 4.0], [ny + 0.6, ny + 0.6], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx + 4.0, ny + 0.6), xytext=(cx + 3.46, ny + 0.6),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))
    ax.text(cx + 3.7, ny + 0.8, 'Нет', fontsize=8, color='#555555')
    nny = ny + 0.6
    nny = draw_process(ax, cx + 4.0, nny, 'Сообщение об ошибке')[1]
    draw_arrow(ax, cx + 4.0, nny, cx + 4.0, nny - 0.4)
    ax.plot([cx + 4.0, cx + 4.0], [nny - 0.4, nny - 0.7], color='#1a1a1a', lw=1.5)
    ax.plot([cx + 4.0, cx + 2.5], [nny - 0.7, nny - 0.7], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx + 2.5, nny - 0.7), xytext=(cx + 4.0, nny - 0.7),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))

    ax.text(cx - 0.2, y + 0.5, 'Да', fontsize=8, color='#555555')
    draw_arrow(ax, cx, y, cx, y - 0.6)
    y -= 0.6

    y = draw_decision(ax, cx, y, 'Выбрано действие\nс продукцией?', size=0.7)[1]
    ax.plot([cx - 1.12, cx - 2.5], [y + 0.7, y + 0.7], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx - 2.5, y + 0.7), xytext=(cx - 1.12, y + 0.7),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))
    ax.text(cx - 1.8, y + 0.9, 'Нет', fontsize=8, color='#555555')
    ly = y + 0.7
    ly = draw_process(ax, cx - 2.5, ly, 'Применить поиск,\nсортировку или фильтр')[1]
    draw_arrow(ax, cx - 2.5, ly, cx - 2.5, ly - 0.4)
    ax.plot([cx - 2.5, cx - 2.5], [ly - 0.4, ly - 0.7], color='#1a1a1a', lw=1.5)
    ax.plot([cx - 2.5, cx], [ly - 0.7, ly - 0.7], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx, ly - 0.7), xytext=(cx - 2.5, ly - 0.7),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))

    ax.text(cx + 0.15, y + 0.5, 'Да', fontsize=8, color='#555555')
    draw_arrow(ax, cx, y, cx, y - 0.6)
    y -= 0.6

    y = draw_decision(ax, cx, y, 'Тип операции?', size=0.7)[1]

    ax.plot([cx + 1.12, cx + 2.5], [y + 0.7, y + 0.7], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx + 2.5, y + 0.7), xytext=(cx + 1.12, y + 0.7),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))
    ax.text(cx + 1.7, y + 0.9, 'Добавление', fontsize=8, color='#555555')
    ay = y + 0.7
    ay = draw_process(ax, cx + 2.5, ay, 'Открытие формы\nдобавления')[1]
    draw_arrow(ax, cx + 2.5, ay, cx + 2.5, ay - 0.4)
    ay -= 0.4
    ay = draw_process(ax, cx + 2.5, ay, 'Ввод данных\nи валидация')[1]
    draw_arrow(ax, cx + 2.5, ay, cx + 2.5, ay - 0.4)
    ay -= 0.4
    ay = draw_process(ax, cx + 2.5, ay, 'Сохранение в БД')[1]

    ax.plot([cx - 1.12, cx - 2.5], [y + 0.7, y + 0.7], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx - 2.5, y + 0.7), xytext=(cx - 1.12, y + 0.7),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))
    ax.text(cx - 2.3, y + 0.9, 'Редактирование', fontsize=8, color='#555555')
    by = y + 0.7
    by = draw_process(ax, cx - 2.5, by, 'Открытие формы\nредактирования')[1]
    draw_arrow(ax, cx - 2.5, by, cx - 2.5, by - 0.4)
    by -= 0.4
    by = draw_process(ax, cx - 2.5, by, 'Изменение данных\nи валидация')[1]
    draw_arrow(ax, cx - 2.5, by, cx - 2.5, by - 0.4)
    by -= 0.4
    by = draw_process(ax, cx - 2.5, by, 'Обновление в БД')[1]

    ax.text(cx + 0.15, y + 0.5, 'Удаление', fontsize=8, color='#555555')
    draw_arrow(ax, cx, y, cx, y - 0.6)
    y -= 0.6
    y = draw_decision(ax, cx, y, 'Подтверждение\nудаления?', size=0.6)[1]
    ax.plot([cx + 0.96, cx + 1.5], [y + 0.6, y + 0.6], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx + 1.5, y + 0.6), xytext=(cx + 0.96, y + 0.6),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))
    ax.text(cx + 1.2, y + 0.8, 'Нет', fontsize=8, color='#555555')
    cy = y + 0.6
    draw_arrow(ax, cx + 1.5, cy, cx + 1.5, cy + 4.0)
    ax.plot([cx + 1.5, cx], [cy + 4.0, cy + 4.0], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx, cy + 4.0), xytext=(cx + 1.5, cy + 4.0),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))

    ax.text(cx - 0.15, y + 0.4, 'Да', fontsize=8, color='#555555')
    draw_arrow(ax, cx, y, cx, y - 0.5)
    y -= 0.5
    y = draw_process(ax, cx, y, 'Удаление записи из БД')[1]

    draw_arrow(ax, cx + 2.5, ay, cx + 2.5, y)
    ax.plot([cx + 2.5, cx], [y, y], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx, y), xytext=(cx + 2.5, y),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))

    draw_arrow(ax, cx - 2.5, by, cx - 2.5, y)
    ax.plot([cx - 2.5, cx], [y, y], color='#1a1a1a', lw=1.5)
    ax.annotate('', xy=(cx, y), xytext=(cx - 2.5, y),
                arrowprops=dict(arrowstyle='->', color='#1a1a1a', lw=1.5))

    draw_arrow(ax, cx, y, cx, y - 0.6)
    y -= 0.6
    y = draw_process(ax, cx, y, 'Обновление списка продукции')[1]
    draw_arrow(ax, cx, y, cx, y - 0.5)
    y -= 0.5

    draw_terminator(ax, cx, y, 'Конец')

    plt.tight_layout()
    plt.savefig('algorithm.pdf', format='pdf', bbox_inches='tight', dpi=300)
    plt.savefig('algorithm.png', format='png', bbox_inches='tight', dpi=150)
    print("Блок-схема сохранена: algorithm.pdf и algorithm.png")

if __name__ == '__main__':
    main()
