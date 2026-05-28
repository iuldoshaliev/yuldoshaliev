import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

def draw_table(ax, x, y, title, fields, pk_field=None, fk_fields=None, width=3.2, row_height=0.35):

    if fk_fields is None:
        fk_fields = []
    header_height = 0.45
    height = header_height + len(fields) * row_height

    rect = FancyBboxPatch((x, y - height), width, height,
                          boxstyle="round,pad=0.02,rounding_size=0.1",
                          facecolor='#D2DFFF', edgecolor='#355CBD', linewidth=2)
    ax.add_patch(rect)

    header = FancyBboxPatch((x, y - header_height), width, header_height,
                            boxstyle="round,pad=0.02,rounding_size=0.1",
                            facecolor='#355CBD', edgecolor='#355CBD', linewidth=2)
    ax.add_patch(header)
    ax.text(x + width / 2, y - header_height / 2, title,
            ha='center', va='center', fontsize=10, fontweight='bold', color='white')

    for i, field in enumerate(fields):
        fy = y - header_height - (i + 0.5) * row_height
        prefix = ''
        color = '#1a1a1a'
        if field == pk_field:
            prefix = '[PK] '
            color = '#355CBD'
        elif field in fk_fields:
            prefix = '[FK] '
            color = '#2a4a9e'
        ax.text(x + 0.1, fy, prefix + field, ha='left', va='center',
                fontsize=9, color=color, fontweight='bold' if field == pk_field else 'normal')

    return x + width / 2, y, x + width / 2, y - height

def draw_relation(ax, x1, y1, x2, y2, label=''):

    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='-', color='#555555', lw=1.5,
                                connectionstyle='arc3,rad=0.1'))
    if label:
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        ax.text(mid_x, mid_y + 0.15, label, ha='center', va='bottom',
                fontsize=8, color='#555555', style='italic')

def main():
    fig, ax = plt.subplots(figsize=(12, 10))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis('off')
    ax.set_title('ER-диаграмма базы данных «Комфорт»', fontsize=16, fontweight='bold', color='#1a1a1a', pad=20)

    t1 = draw_table(ax, 0.5, 9.5, 'product_type',
                    ['id', 'name', 'coefficient'],
                    pk_field='id')
    t2 = draw_table(ax, 4.5, 9.5, 'material_type',
                    ['id', 'name', 'loss_percentage'],
                    pk_field='id')
    t3 = draw_table(ax, 8.5, 9.5, 'workshop',
                    ['id', 'name', 'workshop_type', 'worker_count'],
                    pk_field='id')

    t4 = draw_table(ax, 2.5, 6.0, 'product',
                    ['id', 'article', 'name', 'product_type_id',
                     'min_cost', 'main_material_id'],
                    pk_field='id',
                    fk_fields=['product_type_id', 'main_material_id'])

    t5 = draw_table(ax, 7.0, 6.0, 'product_workshop',
                    ['id', 'product_id', 'workshop_id', 'production_time'],
                    pk_field='id',
                    fk_fields=['product_id', 'workshop_id'])

    t6 = draw_table(ax, 4.5, 2.5, 'user',
                    ['id', 'role', 'full_name', 'login', 'password'],
                    pk_field='id')

    draw_relation(ax, t4[0], t4[1], t1[0], t1[3], 'N:1')
    draw_relation(ax, t4[0], t4[1], t2[0], t2[3], 'N:1')
    draw_relation(ax, t5[0], t5[1], t4[0] + 1.6, t4[3], 'N:1')
    draw_relation(ax, t5[0], t5[1], t3[0], t3[3], 'N:1')

    legend_y = 0.8
    ax.text(0.5, legend_y, '[PK] Первичный ключ    [FK] Внешний ключ', fontsize=10, color='#1a1a1a')

    plt.tight_layout()
    plt.savefig('ER_diagram.pdf', format='pdf', bbox_inches='tight', dpi=300)
    plt.savefig('ER_diagram.png', format='png', bbox_inches='tight', dpi=150)
    print("ER-диаграмма сохранена: ER_diagram.pdf и ER_diagram.png")

if __name__ == '__main__':
    main()
