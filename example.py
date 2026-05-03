import matplotlib.pyplot as plt
import numpy as np

from dwt import get_dwt_mask, get_dwt_mask_with_x

TOLERANCE = 0.01

if __name__ == "__main__":
    size = 1000
    x = np.linspace(0, 4 * np.pi, size)
    input_data = np.sin(x)
    input_data = 2 * np.sin(x) + np.sin(np.pi/2 * x)

    plt.plot(x, input_data, color='blue', label='Original')
    mask = get_dwt_mask(input_data, TOLERANCE)

    output_data = input_data[mask]
    new_x = x[mask]

    print(f'Compression Ratio: {size/len(output_data):.2f}:1')

    plt.plot(new_x, output_data, 'o-', color='red', label='Compressed')
    plt.legend()
    plt.show()
