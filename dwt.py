import numpy as np

def get_dwt_mask(input, tolerance: float):
    # if not isinstance(input, list) or not isinstance(input, np.ndarray):
    #     raise ValueError('maaaaaan')

    input_size = len(input)
    if input_size < 3:
        return np.ones(input_size, dtype=bool)

    NUM_PASSES = int(np.log2(input_size)) + 1

    # default False
    mask = np.zeros(len(input), dtype=bool)
    mask[0] = True
    mask[-1] = True

    for j in range(1, NUM_PASSES + 1):
        n = 2 ** j
        for i in range(1, input_size // n):
            # am making the assumption that the data is evenly spaced
            current_p = input[n*i]
            last_recorded_p = input[n*i - n]

            middle_i = n*i - (n//2)
            middle_p = input[middle_i]

            slope = float(current_p - last_recorded_p) / float(n)
            interpolated_p = slope * (n//2) + last_recorded_p

            if abs(interpolated_p - middle_p) > tolerance:
                mask[middle_i] = True
                mask[n*i] = True
                mask[n*i - n] = True

    return mask

# you might use this when you have a non-uniform x
def get_dwt_mask_with_x(input, x, tolerance: float):
    input_size = len(input)
    if input_size < 3:
        return np.ones(input_size, dtype=bool)

    NUM_PASSES = int(np.log2(input_size)) + 1

    mask = np.zeros(len(input), dtype=bool)
    mask[0] = True
    mask[-1] = True

    for j in range(1, NUM_PASSES + 1):
        n = 2 ** j
        for i in range(0, input_size // n):
            current_p = input[n*i]
            current_x = x[n*i]

            last_recorded_p = input[n*i - n]
            last_recorded_x = x[n*i - n]

            slope = float(current_p - last_recorded_p) / float(current_x - last_recorded_x)

            middle_i = n*i - n//2
            middle_x = x[middle_i]

            middle_p = input[middle_i]
            interpolated_p = slope * (middle_x - last_recorded_x) + last_recorded_p

            if abs(interpolated_p - middle_p) > tolerance:
                mask[middle_i] = True

    return mask
