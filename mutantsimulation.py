import os
import subprocess
from pymol import cmd

cmd.load("whole.pdb", "epha2_mutant")
cmd.load_traj("whole.xtc", "epha2_mutant")

cmd.intra_fit("epha2_mutant and name CA", 1)
cmd.hide("everything")
cmd.show("cartoon", "epha2_mutant")


def spectrum():
    cmd.show("cartoon", "epha2_mutant")
    cmd.spectrum("count", "rainbow", "epha2_mutant")


def mutation():
    cmd.show("cartoon", "epha2_mutant")
    cmd.color("gray80", "epha2_mutant")
    cmd.color("red", "epha2_mutant and resi 109")
    cmd.show("sticks", "epha2_mutant and resi 109")


def set_camera():
    view = (
        -0.8658815026283264, 0.47593265771865845, -0.15407221019268036,
        0.48647594451904297, 0.7293315529823303, -0.4810590445995331,
        -0.11658186465501785, -0.4914917051792145, -0.8630435466766357,
        -3.7481077015399933e-06, 1.7970800399780273e-05,
        -168.46194458007812, 68.56401062011719, 68.9787368774414,
        32.32603454589844, 107.79618072509766, 229.1277313232422,
        -20.0)

    cmd.set_view(view)


def save_image(filename="epha2_mutant.png"):
    cmd.png(filename, width = 1920, height = 1080, ray = 1)


def save_movie(filename="epha2_mutant.mp4"):
    number_of_frames = cmd.count_states("epha2_mutant")
    cmd.mset("1 -{}".format(number_of_frames))
    os.makedirs("frames", exist_ok = True)
    cmd.mpng("frames/frame_", 1, number_of_frames)

    subprocess.run([
        "ffmpeg", "-y", "-framerate", "30", "-i", "frames/frame_%04d.png", "-c:v",
        "libx264", "-pix_fmt", "yuv420p", filename], check = True)


def commands():
    cmd.extend("show_spectrum", spectrum)
    cmd.extend("show_mutation", mutation)
    cmd.extend("set_camera", set_camera)
    cmd.extend("save_image", save_image)
    cmd.extend("save_movie", save_movie)


commands()
set_camera()