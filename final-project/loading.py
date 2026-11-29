# test
import time


def loading_animation(resolution_x :int = 10, resolution_y :int = 20):
    char = "█"
    counter = 0
    line = 1
    while True:
        for i in range(resolution_x * resolution_y):
            if i == counter % (resolution_x * resolution_y - 1):
                print(char, end="")
            else:
                print(" ", end="")
            if (i+1) % resolution_y == 0:
                # print(f"newline, i={i}, counter={counter}, resolution_x={resolution_x}")
                print("")
                line += 1
            # else:
            #     print(f"newline, i={i}, counter={counter}, resolution_x={resolution_x}")
        counter += 1
        time.sleep(0.3)
        # if counter == resolution_x * resolution_y - 1:
        #     counter = 0

loading_animation()
