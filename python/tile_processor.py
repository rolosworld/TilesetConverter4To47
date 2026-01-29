from PIL import Image
import numpy as np
import sys
import random
import math

tileset = [
    ['0:0','0:3','0:0','1:0','1:0','1:0','1:0','0:3','3:0','2:3','1:0','1:0','1:0','1:0','2:0','3:0','0:0','1:0','2:0','2:3','1:0','1:0','1:0','0:3'],
    ['1:1','1:3','1:1','2:2','2:1','2:2','2:1','1:3','2:1','2:2','2:1','3:0','3:0','2:2','2:1','2:2','1:1','3:0','3:0','3:0','3:0','3:0','3:0','1:3'],
    ['1:1','1:3','1:1','2:3','2:0','2:3','2:0','1:3','1:1','2:3','2:0','3:0','3:0','2:3','2:0','1:3','1:1','3:0','2:0','3:0','','',      '3:0','2:3'],
    ['1:1','1:3','1:1','2:2','2:1','2:2','2:1','1:3','1:1','3:0','3:0','3:0','3:0','3:0','3:0','1:3','1:1','3:0','3:0','2:2','','',      '3:0','2:2'],
    ['1:1','1:3','1:1','2:3','2:0','2:3','2:0','1:3','1:1','3:0','3:0','3:0','3:0','3:0','3:0','1:3','2:0','3:0','3:0','3:0','3:0','2:3','3:0','1:3'],
    ['0:1','0:2','0:1','1:2','1:2','1:2','1:2','0:2','1:1','2:2','2:1','3:0','3:0','2:2','2:1','1:3','2:1','3:0','3:0','3:0','2:1','3:0','3:0','1:3'],
    ['0:0','0:3','0:0','1:0','1:0','1:0','1:0','0:3','2:0','2:3','2:0','3:0','3:0','2:3','2:0','2:3','1:1','3:0','3:0','3:0','3:0','3:0','3:0','1:3'],
    ['0:1','0:2','0:1','1:2','1:2','1:2','1:2','0:2','3:0','2:2','1:2','1:2','1:2','1:2','2:1','3:0','0:1','1:2','1:2','1:2','2:1','2:2','1:2','0:2']
]

def process_minimal_tileset(tiles, row):
    processed_tileset = []
    count = 0;
    max_row_idx = len(tiles) - 1
    for set_conf in tileset:
        ptileset = []
        for conf in set_conf:
            if conf == '':
                ptileset.append(None)
                count = count + 1
                continue

            (tile_id, rotation_multiplier) = conf.split(":")
            tile_id = int(tile_id)
            rotation_multiplier = int(rotation_multiplier)

            row_idx = row
            if row < 0:
                row_idx = random.randint(0, max_row_idx)
            tile = tiles[row_idx][tile_id].copy()
            if rotation_multiplier > 0:
                tile = tile.rotate(rotation_multiplier * 90)

            ptileset.append(tile)
            count = count + 1
        
        processed_tileset.append(ptileset)
    return count, processed_tileset
    

def process_tile_template(template_filename, sprite_size):
    img = Image.open(template_filename)
    print(f"Original image size: {img.size}")
    w, h = img.size
    print(f"w:{w}, h:{h}")
    
    tiles = []
    rows = int(h / sprite_size)
    for row in range(rows):
        tiles.append([])
        for col in range(4):
            left = col * sprite_size
            upper = row * sprite_size
            box = (left, upper, left + sprite_size, upper + sprite_size)
            tile = img.crop(box)
            tiles[row].append(tile)

    processed_tileset = []
    total_tiles = 0
    tiles_count = 0
    tiles_per_row = 0
    tiles_per_col = 0
    for row in range(rows):
        tiles_count, result = process_minimal_tileset(tiles, row)
        if tiles_per_row == 0:
            tiles_per_col = int(len(result))
            tiles_per_row = int(tiles_count / tiles_per_col)
        processed_tileset.append(result)
        total_tiles = total_tiles + tiles_count

    # Randomize
    if rows > 1:
        tiles_count, result = process_minimal_tileset(tiles, -1)
        processed_tileset.append(result)
        total_tiles = total_tiles + tiles_count

    print(f"Total tiles: {total_tiles}")

    width = sprite_size * tiles_per_row
    height = sprite_size * tiles_per_col * len(processed_tileset)
    merged_img = Image.new('RGBA', (width, height))

    j = 0
    for row in processed_tileset:
        for ptileset in row:
            i = 0
            for tile in ptileset:
                if tile is not None:
                    merged_img.paste(tile, [i * sprite_size, j * sprite_size])
                i = i + 1
            j = j + 1
    
    # Save the merged tileset
    merged_img.save('tileset.png')
    print(f"Saved merged tileset as tileset.png (size: {merged_img.size})")
    
    return processed_tileset, merged_img

if __name__ == "__main__":
    if len(sys.argv) > 1:
        user_argument = sys.argv[1]
        sprite_size = int(sys.argv[2])
        print(f"Argument received: {user_argument} {sprite_size}")
        process_tile_template(user_argument, sprite_size)
    else:
        print("No argument provided.")
