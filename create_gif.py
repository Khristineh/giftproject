# create_gif.py
# Combines multiple images into a single animated GIF using the imageio library.

import imageio.v3 as iio

# List of image file paths, in the order they should appear in the GIF
filenames = ['team-pic1.png', 'team-pic2.png']

# Load each image's data using imageio
images = [iio.imread(filename) for filename in filenames]

# Write out the final GIF
# duration = how long each frame shows, in milliseconds
# loop = 0 means loop forever
iio.imwrite('team.gif', images, duration=500, loop=0)
