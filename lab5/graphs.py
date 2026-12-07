import sys
sys.setrecursionlimit(10000)
import matplotlib.pyplot as plt
import pandas as pd

# Данные из твоего файла
data = {
    'threads': [2, 4, 8, 16],
    'assign_time': [94394.656, 47006.391, 21754.732, 35616.411],
    'total_time': [160031.962, 105429.420, 74613.063, 106632.544]
}

df = pd.DataFrame(data)

# Переводим миллисекунды в секунды для красоты
df['assign_time_sec'] = df['assign_time'] / 1000.0
df['total_time_sec'] = df['total_time'] / 1000.0

# Настройка общего стиля
plt.style.use('seaborn-v0_8-whitegrid')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# --- График 1: Время работы всей программы ---
ax1.plot(df['threads'], df['total_time_sec'], marker='o', color='#1f77b4', linewidth=2, markersize=8)
ax1.set_title('Время работы всей программы от количества потоков', fontsize=14, pad=15)
ax1.set_xlabel('Количество потоков', fontsize=12)
ax1.set_ylabel('Время (секунды)', fontsize=12)
ax1.set_xticks(df['threads'])
ax1.grid(True, linestyle='--', alpha=0.7)

# Добавляем подписи значений над точками (График 1)
for i, txt in enumerate(df['total_time_sec']):
    ax1.annotate(f'{txt:.2f} с', (df['threads'][i], df['total_time_sec'][i]), 
                 textcoords="offset points", xytext=(0,10), ha='center', fontsize=10)

# --- График 2: Время работы функции (assign_time) ---
ax2.plot(df['threads'], df['assign_time_sec'], marker='s', color='#ff7f0e', linewidth=2, markersize=8)
ax2.set_title('Время работы функции от количества потоков', fontsize=14, pad=15)
ax2.set_xlabel('Количество потоков', fontsize=12)
ax2.set_ylabel('Время (секунды)', fontsize=12)
ax2.set_xticks(df['threads'])
ax2.grid(True, linestyle='--', alpha=0.7)

# Добавляем подписи значений над точками (График 2)
for i, txt in enumerate(df['assign_time_sec']):
    ax2.annotate(f'{txt:.2f} с', (df['threads'][i], df['assign_time_sec'][i]), 
                 textcoords="offset points", xytext=(0,10), ha='center', fontsize=10)

# Отображение графиков
plt.tight_layout()
plt.savefig('performance_graphs.png', dpi=300) # Сохраняем картинку в папку
plt.show()