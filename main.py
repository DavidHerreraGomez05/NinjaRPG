import pygame
import sys
import json
import os
import random
import math
import copy

# --- CONFIGURACIÓN DEL MAPA Y PANTALLA ---
TILE_SIZE = 16
MAP_WIDTH = 22
MAP_HEIGHT = 11
SCALE = 3   

MAP_PIXEL_WIDTH = MAP_WIDTH * TILE_SIZE * SCALE
MAP_PIXEL_HEIGHT = MAP_HEIGHT * TILE_SIZE * SCALE
UI_WIDTH = 280 
FPS = 60

# --- CONFIGURACIÓN DEL SPRITESHEET DEL JUGADOR ---
SHEET_WIDTH = 256
SHEET_HEIGHT = 544
SHEET_COLS = 8
SHEET_ROWS = 17

SPRITE_WIDTH = SHEET_WIDTH // SHEET_COLS
SPRITE_HEIGHT = SHEET_HEIGHT // SHEET_ROWS

# --- LISTAS DE ENTIDADES ---
NPC_LIST = [
    'Boy', 
    'CamouflageGreen', 
    'CamouflageRed', 
    'Cavegirl', 
    'Cavegirl2', 
    'CaveLion', 
    'CaveLion2', 
    'Caveman', 
    'Caveman2', 
    'Child',
    'DemonGreen',
    'DemonRed',
    'EggBoy',
    'EggGirl',
    'Eskimo',
    'FighterRed',
    'FighterWhite',
    'Flam',
    'GladiatorBlue',
    'GoldStatue',
    'GreenPig',
    'Hunter',
    'Inspector',
    'Knight',
    'KnightGold',
    'Lion',
    'LionBoy',
    'LionOrange',
    'LionYellow',
    'ManGreen',
    'MaskFrog',
    'MaskGoldRacoon',
    'MaskRacoon',
    'Master',
    'Monk',
    'Monk2',
    'Monkey',
    'MonkeyBoxerBlue',
    'MonkeyBoxerRed',
    'NinjaBlue',
    'NinjaBlue2',
    'NinjaBomb',
    'NinjaDark',
    'NinjaEskimo',
    'NinjaFire',
    'NinjaGray',
    'NinjaGreen',
    'NinjaLeaf',
    'NinjaMageBlack',
    'NinjaMageOrange',
    'NinjaMasked',
    'NinjaRed',
    'NinjaRed2',
    'NinjaThunder',
    'NinjaWater',
    'NinjaYellow',
    'Noble',
    'OldMan',
    'OldMan2',
    'OldMan3',
    'OldWoman',
    'Pig',
    'Princess',
    'RedGladiator',
    'RedNinja3',
    'RobotCamouflage',
    'RobotGreen',
    'RobotGrey',
    'Samurai',
    'SamuraiBlue',
    'SamuraiRed',
    'Shaman',
    'ShamanLion',
    'Skeleton',
    'SkeletonDemon',
    'SorcererBlack',
    'SorcererOrange',
    'Spirit',
    'Statue',
    'Sultan',
    'Sultan2',
    'Tengu',
    'Tengu2',
    'Vampire',
    'Village6',
    'Villager',
    'Villager2',
    'Villager3',
    'Villager4',
    'Villager5',
    'Villager6',
    'Woman'
]

ANIMAL_LIST = [
    'Cat',
    'CatBlack',
    'CatCyclop',
    'CatOrange',
    'CatWhite',
    'Chicken',
    'Cow',
    'Dog',
    'DogBlack',
    'DogOrange',
    'DogYellow',
    'Donkey',
    'Fish',
    'Frog',
    'Hamster',
    'Horse',
    'Hyena',
    'Lion',
    'LionCub',
    'Lioness',
    'Monkey',
    'Parrot',
    'Pig',
    'WildBoar'
]

MONSTER_LIST = [
    'Axolot',
    'AxolotBlue',
    'Bamboo',
    'BambooYellow',
    'Bear',
    'Beast',
    'Beast2',
    'BlueBat',
    'Butterfly',
    'ButterflyBlue',
    'Cyclope',
    'Cyclope2',
    'Dragon',
    'DragonYellow',
    'Eye',
    'Eye2',
    'Fish',
    'FishRed',
    'Flam',
    'Flam2',
    'GoldRacoon',
    'GreenOctopus',
    'Grey Trex',
    'HeartGreen',
    'HeartRed',
    'KappaGreen',
    'KappaRed',
    'LanternGreen',
    'LanternRed',
    'Larva',
    'Larva2',
    'Lizard',
    'Lizard2',
    'Mole',
    'Mole2',
    'Mollusc',
    'Mollusc2',
    'Mouse',
    'MouseBlack',
    'Mushroom',
    'Mushroom2',
    'Octopus',
    'Octopus2',
    'Owl',
    'Owl2',
    'Panda',
    'Racoon',
    'RedOctopus',
    'Reptile',
    'Reptile2',
    'Skull',
    'SkullBlue',
    'Slime',
    'Slime2',
    'Slime3',
    'Slime4',
    'Snake',
    'Snake2',
    'Snake3',
    'Snake4',
    'SpiderRed',
    'SpiderYellow',
    'Spirit',
    'Spirit2',
    'TRex',
    'YellowsBat'
]

BOSS_LIST = ['GiantRacoon', 'GiantBamboo']

BOSS_ANIMATIONS = {
    'GiantRacoon': {'Idle': 6, 'Attack': 4, 'Charge': 2, 'Jump': 5},
    'GiantBamboo': {'Idle': 6, 'Walk': 12, 'Attack': 5, 'Charge': 3}
}

# --- LISTA MAESTRA DE ITEMS ---
ITEM_CATEGORIES = {
    'Food': [
        'Beaf', 'Calamari', 'Fish', 'FortuneCookie', 'Honey', 
        'Meat', 'Noodle', 'Nut', 'Nut2', 'Octopus', 
        'Onigiri', 'Seed1', 'Seed2', 'Seed3', 'SeedBig1', 
        'SeedBig2', 'SeedBig3', 'SeedLarge', 'SeedLargeWhite', 
        'Shrimp', 'Sushi', 'Sushi2', 'TeaLeaf', 'Yakitori'
    ],
    'Projectile': [
        'Arrow', 'Bomb', 'Caltrop', 'CrateDynamite', 'Dynamite', 'Kunai', 'Shuriken'
    ],
    'Resource': [
        'BarCopper', 'BarGold', 'BarIron', 'BarMithril', 'BarPurple', 'BarSilver', 
        'Branch', 'Feather', 'GemGreen', 'GemPurple', 'GemRed', 'GemYellow', 
        'Grass', 'Rock', 'Water' 
    ],
    'Scroll': [
        'Scroll', 'ScrollEmpty', 'ScrollFire', 'ScrollIce', 'ScrollPlant', 'ScrollRock', 'ScrollThunder'
    ],
    'Tool': [
        'Anvil', 'Axe', 'Hammer', 'Hoe', 'Pickaxe', 'Shovel', 'Sickle', 'WateringCan'
    ],
    'Treasure': [
        'Coin2', 'GoldKey', 'SilverKey', 'GoldCup', 'SilverCup'
    ],
    'Weapons':[
        'Katana', 'Sword2'
    ]
}

ALL_ITEMS = []
for folder, items in ITEM_CATEGORIES.items():
    for item in items:
        ALL_ITEMS.append((folder, item))

# --- CLASES BASE ---

class SpriteSheet:
    def __init__(self, filename):
        try:
            self.sheet = pygame.image.load(filename).convert_alpha()
        except pygame.error:
            print(f"No se pudo cargar: {filename}")
            self.sheet = pygame.Surface((64, 64))
            self.sheet.fill((255, 0, 255))

    def get_image(self, fila, columna, width, height):
        x = columna * width
        y = fila * height
        image = pygame.Surface((width, height), pygame.SRCALPHA)
        image.blit(self.sheet, (0, 0), (x, y, width, height))
        return pygame.transform.scale(image, (width * SCALE, height * SCALE))

class Tileset:
    def __init__(self, filename):
        self.tiles = []
        try:
            self.sheet = pygame.image.load(filename).convert_alpha()
            width, height = self.sheet.get_width(), self.sheet.get_height()
            
            for y in range(0, height, TILE_SIZE):
                for x in range(0, width, TILE_SIZE):
                    rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
                    image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                    image.blit(self.sheet, (0, 0), rect)
                    self.tiles.append(pygame.transform.scale(image, (TILE_SIZE * SCALE, TILE_SIZE * SCALE)))
        except pygame.error:
            print(f"Falta tileset (se usará dummy): {filename}")
            img = pygame.Surface((TILE_SIZE * SCALE, TILE_SIZE * SCALE), pygame.SRCALPHA)
            img.fill((255, 0, 0, 100))
            self.tiles.append(img)

class EntityTileset:
    def __init__(self, folder, entity_list):
        self.tiles = []
        for name in entity_list:
            path = f'{folder}/{name}/SpriteSheet.png'
            try:
                sheet = pygame.image.load(path).convert_alpha()
                
                if folder == 'Animals':
                    frame_w = sheet.get_width() // 2
                    frame_h = sheet.get_height()
                else:
                    frame_w = 16
                    frame_h = 16
                    
                img = pygame.Surface((frame_w, frame_h), pygame.SRCALPHA)
                img.blit(sheet, (0, 0), (0, 0, frame_w, frame_h))
                self.tiles.append(pygame.transform.scale(img, (16 * SCALE, 16 * SCALE)))
                
            except pygame.error:
                print(f"Falta la entidad: {path}")
                img = pygame.Surface((16 * SCALE, 16 * SCALE), pygame.SRCALPHA)
                color = (255, 255, 0, 150) if folder == 'Character' else (255, 50, 50, 150)
                img.fill(color) 
                self.tiles.append(img)

class ItemTileset:
    def __init__(self, base_folder, item_list):
        self.tiles = []
        self.item_frames = {} 

        for item_id, (folder, name) in enumerate(item_list):
            path = f'{base_folder}/{folder}/{name}.png'
            try:
                img = pygame.image.load(path).convert_alpha()
                width = img.get_width()
                height = img.get_height()
                
                frames = []
                if width > height:
                    num_frames = width // height
                    for i in range(num_frames):
                        frame_surf = pygame.Surface((height, height), pygame.SRCALPHA)
                        frame_surf.blit(img, (0, 0), (i * height, 0, height, height))
                        frames.append(pygame.transform.scale(frame_surf, (height * SCALE, height * SCALE)))
                else:
                    frames.append(pygame.transform.scale(img, (width * SCALE, height * SCALE)))
                    
                self.item_frames[item_id] = frames
                self.tiles.append(frames[0]) 

            except pygame.error:
                print(f"Falta el item: {path}")
                img = pygame.Surface((16 * SCALE, 16 * SCALE), pygame.SRCALPHA)
                img.fill((255, 255, 0, 150))
                self.tiles.append(img)
                self.item_frames[item_id] = [img]

class ItemEntity(pygame.sprite.Sprite):
    def __init__(self, frames, x, y, name, map_data, grid_x, grid_y):
        super().__init__()
        self.frames = frames 
        self.frame_index = 0
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.x = x + (TILE_SIZE * SCALE - self.rect.width) // 2
        self.rect.y = y + (TILE_SIZE * SCALE - self.rect.height) // 2
        
        self.name = name
        self.map_data = map_data
        self.grid_x = grid_x
        self.grid_y = grid_y
        
        self.animation_timer = 0
        self.animation_speed = 0.15 
        
    def update(self, dt):
        if len(self.frames) > 1:
            self.animation_timer += dt
            if self.animation_timer >= self.animation_speed:
                self.animation_timer = 0
                self.frame_index = (self.frame_index + 1) % len(self.frames)
                self.image = self.frames[self.frame_index]

class BlockEntity(pygame.sprite.Sprite):
    def __init__(self, image, x, y, grid_x, grid_y, map_data):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.map_data = map_data
        
        self.moving = False
        self.move_dir = None
        self.target_x = x
        self.target_y = y
        
        self.exact_x = float(x)
        self.exact_y = float(y)
        
        # 0.5 significa que tardará 1.6 segundos enteros en mover la caja.
        self.speed = 0.5 

    def can_move(self, direction, blocks_group, npcs_group, monsters_group):
        dx, dy = 0, 0
        if direction == 'up': dy = -1
        elif direction == 'down': dy = 1
        elif direction == 'left': dx = -1
        elif direction == 'right': dx = 1

        next_x = self.grid_x + dx
        next_y = self.grid_y + dy

        if not (0 <= next_x < MAP_WIDTH and 0 <= next_y < MAP_HEIGHT):
            return False

        if self.map_data['collision'][next_y][next_x] == 1:
            return False

        for b in blocks_group:
            if b != self and b.grid_x == next_x and b.grid_y == next_y:
                return False
                
        grid_size = TILE_SIZE * SCALE
        target_rect = pygame.Rect(next_x * grid_size, next_y * grid_size, grid_size, grid_size)
        
        if npcs_group:
            for n in npcs_group:
                if target_rect.colliderect(n.get_hitbox()): return False
        if monsters_group:
            for m in monsters_group:
                if target_rect.colliderect(m.get_hitbox()): return False

        return True

    def start_move(self, direction):
        self.moving = True
        self.move_dir = direction
        dx, dy = 0, 0
        if direction == 'up': dy = -1
        elif direction == 'down': dy = 1
        elif direction == 'left': dx = -1
        elif direction == 'right': dx = 1

        tile_id = self.map_data['block'][self.grid_y][self.grid_x]
        self.map_data['block'][self.grid_y][self.grid_x] = -1
        
        self.grid_x += dx
        self.grid_y += dy
        
        self.map_data['block'][self.grid_y][self.grid_x] = tile_id

        grid_size = TILE_SIZE * SCALE
        self.target_x = self.grid_x * grid_size
        self.target_y = self.grid_y * grid_size
        
        self.exact_x = float(self.rect.x)
        self.exact_y = float(self.rect.y)

    def update(self, dt):
        if self.moving:
            if self.move_dir == 'up':
                self.exact_y -= self.speed
                if self.exact_y <= self.target_y:
                    self.exact_y = self.target_y
                    self.moving = False
            elif self.move_dir == 'down':
                self.exact_y += self.speed
                if self.exact_y >= self.target_y:
                    self.exact_y = self.target_y
                    self.moving = False
            elif self.move_dir == 'left':
                self.exact_x -= self.speed
                if self.exact_x <= self.target_x:
                    self.exact_x = self.target_x
                    self.moving = False
            elif self.move_dir == 'right':
                self.exact_x += self.speed
                if self.exact_x >= self.target_x:
                    self.exact_x = self.target_x
                    self.moving = False
            
            # Aplicamos los decimales al rectángulo real del juego
            self.rect.x = round(self.exact_x)
            self.rect.y = round(self.exact_y)


class Entity(pygame.sprite.Sprite):
    def __init__(self, sheet_path, x, y, name="Unknown", map_data=None, entity_type="npc"):
        super().__init__()
        self.name = name 
        self.is_interacting = False
        self.sheet = SpriteSheet(sheet_path)
        self.map_data = map_data
        self.entity_type = entity_type
        
        self.speed = 1.5 if entity_type == 'monster' else 1.0
        
        self.vel_x = 0
        self.vel_y = 0
        
        folder_path = os.path.dirname(sheet_path)
        face_path = os.path.join(folder_path, 'Faceset.png')
        try:
            face_img = pygame.image.load(face_path).convert_alpha()
            self.faceset = pygame.transform.scale(face_img, (face_img.get_width() * SCALE, face_img.get_height() * SCALE))
        except pygame.error:
            self.faceset = None 
            
        def get_img(row, col):
            return self.sheet.get_image(row, col, 16, 16)
            
        if entity_type == 'animal':
            # Al tener solo 2 frames, el ancho de cada uno es la mitad del total
            frame_w = self.sheet.sheet.get_width() // 2
            frame_h = self.sheet.sheet.get_height()
            
            img_idle_r = self.sheet.get_image(0, 0, frame_w, frame_h)
            img_walk_r = self.sheet.get_image(0, 1, frame_w, frame_h)
            img_idle_l = pygame.transform.flip(img_idle_r, True, False)
            img_walk_l = pygame.transform.flip(img_walk_r, True, False)
            
            self.animations_idle = {
                'right': [img_idle_r], 'left': [img_idle_l],
                'down':  [img_idle_r], 'up':   [img_idle_r] 
            }
            self.animations_walk = {
                'right': [img_idle_r, img_walk_r], 'left': [img_idle_l, img_walk_l],
                'down':  [img_idle_r, img_walk_r], 'up':   [img_idle_r, img_walk_r]
            }
        else:
            # Los NPCs normales siguen usando 16x16
            self.animations_idle = {
                'down':  [get_img(0, 0)],
                'up':    [get_img(0, 1)],
                'left':  [get_img(0, 2)],
                'right': [get_img(0, 3)],
            }
            self.animations_walk = {
                'down':  [get_img(1, 0), get_img(0, 0), get_img(3, 0), get_img(0, 0)],
                'up':    [get_img(1, 1), get_img(0, 1), get_img(3, 1), get_img(0, 1)],
                'left':  [get_img(1, 2), get_img(0, 2), get_img(3, 2), get_img(0, 2)],
                'right': [get_img(1, 3), get_img(0, 3), get_img(3, 3), get_img(0, 3)],
            }
        
        self.direction = random.choice(['down', 'up', 'left', 'right'])
        self.walking = False
        self.frame_index = 0
        self.image = self.animations_idle[self.direction][0]
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        
        self.start_x = x
        self.start_y = y
        self.max_wander_dist = 4 * TILE_SIZE * SCALE
        
        self.animation_speed = 0.2
        self.animation_timer = 0
        self.state_timer = random.uniform(1.0, 4.0)

        self.max_hp = 3
        self.current_hp = self.max_hp
        
        self.show_bubble = False
        self.bubble_y_offset = 0.0
        self.bubble_frame = 0
        self.bubble_timer = 0.0

    def get_hitbox(self):
        hb = pygame.Rect(0, 0, 24, 30)
        hb.centerx = self.rect.centerx
        hb.centery = self.rect.centery + 3
        return hb

    def take_damage(self, amount):
        self.current_hp -= amount
        if self.current_hp <= 0:
            self.kill() 

    def draw_health_bar(self, surface, offset_x, offset_y, bg_img=None):
        if self.current_hp < self.max_hp:
            if bg_img:
                bg_w = bg_img.get_width()
                bg_h = bg_img.get_height()
                
                bx = self.rect.centerx + offset_x - (bg_w // 2)
                by = self.rect.top + offset_y - (5 * SCALE) 
                
                surface.blit(bg_img, (bx, by))
                
                border = 1 * SCALE
                inner_w = bg_w - (border * 2)
                inner_h = bg_h - (border * 2)
                
                fill_w = int(inner_w * (self.current_hp / self.max_hp))
                
                if fill_w > 0:
                    fill_rect = pygame.Rect(bx + border, by + border, fill_w, inner_h)
                    pygame.draw.rect(surface, (215, 40, 40), fill_rect)

            else:
                bar_width = 30
                bar_height = 5
                fill = (self.current_hp / self.max_hp) * bar_width
                
                bx = self.rect.centerx + offset_x - (bar_width // 2)
                by = self.rect.top + offset_y - 10
                
                outline_rect = pygame.Rect(bx, by, bar_width, bar_height)
                fill_rect = pygame.Rect(bx, by, fill, bar_height)
                
                pygame.draw.rect(surface, (200, 0, 0), outline_rect) 
                pygame.draw.rect(surface, (0, 200, 0), fill_rect)   
                pygame.draw.rect(surface, (255, 255, 255), outline_rect, 1) 

    def check_collision(self, test_rect, blocks=None):
        if not self.map_data: return False
        hitbox = pygame.Rect(0, 0, 32, 32) 
        hitbox.centerx = test_rect.centerx
        hitbox.centery = test_rect.centery + 10  
        
        grid_size = TILE_SIZE * SCALE
        
        # Comprobamos los bloques
        if blocks:
            for b in blocks:
                if hitbox.colliderect(b.rect):
                    return True

        # Comprobamos el mapa normal
        for pt in [hitbox.topleft, hitbox.topright, hitbox.bottomleft, hitbox.bottomright, hitbox.center]:
            gx = int(pt[0] // grid_size)
            gy = int(pt[1] // grid_size)
            if 0 <= gx < MAP_WIDTH and 0 <= gy < MAP_HEIGHT:
                if self.map_data['collision'][gy][gx] == 1:
                    return True
        return False

    def update(self, dt, blocks=None):
        if self.is_interacting:
            self.walking = False
            self.vel_x, self.vel_y = 0, 0
            self.image = self.animations_idle[self.direction][0]
            return

        self.state_timer -= dt
        if self.state_timer <= 0:
            self.state_timer = random.uniform(2.0, 5.0)
            self.walking = random.choice([True, False, False])
            
            if self.walking:
                angle = random.uniform(0, 2 * math.pi)
                self.vel_x = math.cos(angle) * self.speed
                self.vel_y = math.sin(angle) * self.speed
                
                if abs(self.vel_x) > abs(self.vel_y):
                    self.direction = 'right' if self.vel_x > 0 else 'left'
                else:
                    self.direction = 'down' if self.vel_y > 0 else 'up'
            else:
                self.vel_x = 0
                self.vel_y = 0
                
            self.frame_index = 0

        if self.walking and not self.is_interacting:
            move_x = round(self.vel_x)
            move_y = round(self.vel_y)
            is_chasing = getattr(self, 'is_chasing', False)
            
            if move_x != 0:
                self.rect.x += move_x
                
                out_of_bounds = self.rect.left < 0 or self.rect.right > MAP_PIXEL_WIDTH
                dist_x = abs(self.rect.x - move_x - self.start_x)
                new_dist_x = abs(self.rect.x - self.start_x)
                too_far = not is_chasing and (new_dist_x > self.max_wander_dist) and (new_dist_x > dist_x)
                
                if self.check_collision(self.rect, blocks) or out_of_bounds or too_far: 
                    self.rect.x -= move_x 
                    if not is_chasing: self.vel_x *= -1 

            if move_y != 0:
                self.rect.y += move_y
                
                out_of_bounds = self.rect.top < 0 or self.rect.bottom > MAP_PIXEL_HEIGHT
                dist_y = abs(self.rect.y - move_y - self.start_y)
                new_dist_y = abs(self.rect.y - self.start_y)
                too_far = not is_chasing and (new_dist_y > self.max_wander_dist) and (new_dist_y > dist_y)
                
                if self.check_collision(self.rect, blocks) or out_of_bounds or too_far: 
                    self.rect.y -= move_y 
                    if not is_chasing: self.vel_y *= -1

        self.animation_timer += dt
        if self.animation_timer >= self.animation_speed:
            self.animation_timer = 0
            if self.walking:
                self.frame_index = (self.frame_index + 1) % len(self.animations_walk[self.direction])
                self.image = self.animations_walk[self.direction][self.frame_index]
            else:
                self.image = self.animations_idle[self.direction][0]

class BossTileset:
    def __init__(self, boss_list):
        self.tiles = []
        for name in boss_list:
            path = f'Boss/{name}/Idle.png'
            try:
                sheet = pygame.image.load(path).convert_alpha()
                frames = BOSS_ANIMATIONS[name]['Idle']
                w = sheet.get_width() // frames
                h = sheet.get_height()
                img = pygame.Surface((w, h), pygame.SRCALPHA)
                img.blit(sheet, (0, 0), (0, 0, w, h))
                self.tiles.append(pygame.transform.scale(img, (TILE_SIZE * SCALE, TILE_SIZE * SCALE)))
            except (pygame.error, FileNotFoundError):
                print(f"Falta miniatura de Boss: {path}")
                img = pygame.Surface((TILE_SIZE * SCALE, TILE_SIZE * SCALE), pygame.SRCALPHA)
                img.fill((200, 0, 200, 150)) # Morado translúcido para errores
                self.tiles.append(img)

class BossEntity(pygame.sprite.Sprite):
    def __init__(self, x, y, name, map_data, grid_x=0, grid_y=0):
        super().__init__()
        self.name = name
        self.map_data = map_data
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.animations = {}
        self.is_interacting = False
        self.talked = False
        
        face_path = f'Boss/{name}/Faceset.png'
        try:
            face_img = pygame.image.load(face_path).convert_alpha()
            self.faceset = pygame.transform.scale(face_img, (face_img.get_width() * SCALE, face_img.get_height() * SCALE))
        except pygame.error:
            self.faceset = None 
            
        self.show_bubble = False
        self.bubble_y_offset = 0.0
        self.bubble_frame = 0
        self.bubble_timer = 0.0
        self.direction = 'down'
        
        # Cargar todos los PNGs de este boss automáticamente
        for anim_name, frames_count in BOSS_ANIMATIONS[name].items():
            path = f'Boss/{name}/{anim_name}.png'
            anim_frames = []
            try:
                sheet = pygame.image.load(path).convert_alpha()
                w = sheet.get_width() // frames_count
                h = sheet.get_height()
                for i in range(frames_count):
                    img = pygame.Surface((w, h), pygame.SRCALPHA)
                    img.blit(sheet, (0, 0), (i * w, 0, w, h))
                    anim_frames.append(pygame.transform.scale(img, (w * SCALE, h * SCALE)))
            except (pygame.error, FileNotFoundError):
                print(f"Falta animación de Boss: {path}")
                img = pygame.Surface((64 * SCALE, 64 * SCALE), pygame.SRCALPHA)
                img.fill((255, 0, 0))
                anim_frames.append(img)
            self.animations[anim_name] = anim_frames

        self.state = 'Idle'
        self.frame_index = 0
        self.image = self.animations[self.state][0]
        self.rect = self.image.get_rect(midbottom=(x + (TILE_SIZE * SCALE)//2, y + (TILE_SIZE * SCALE)))
        self.anim_timer = 0
        self.anim_speed = 0.15
        self.state_timer = 2.0
        self.max_hp = 30
        self.current_hp = self.max_hp
        self.speed = 1.0 if name == 'GiantBamboo' else 2.0

    def get_hitbox(self):
        hb = self.rect.inflate(-self.rect.width * 0.4, -self.rect.height * 0.6)
        hb.bottom = self.rect.bottom
        return hb

    def take_damage(self, amount):
        self.current_hp -= amount
        if self.current_hp <= 0:
            self.kill()
            
    def draw_boss_ui(self, surface, font):
        if self.current_hp > 0 and self.talked:
            bw = 130 * SCALE
            bh = 8 * SCALE
            bx = (MAP_PIXEL_WIDTH - bw) // 2
            by = 10 * SCALE
            
            # Fondo gris (interior)
            pygame.draw.rect(surface, (50, 50, 50), (bx + SCALE, by + SCALE, bw - 2*SCALE, bh - 2*SCALE))
            
            # Relleno rojo (interior)
            inner_w = bw - 2*SCALE
            fill = int((self.current_hp / self.max_hp) * inner_w)
            if fill > 0:
                pygame.draw.rect(surface, (200, 40, 40), (bx + SCALE, by + SCALE, fill, bh - 2*SCALE))
                
            # Borde negro perfecto de grosor SCALE
            pygame.draw.rect(surface, (0, 0, 0), (bx, by, bw, bh), SCALE)
            
            # Texto del nombre del Boss
            name_text = font.render(self.name, True, (255, 255, 255))
            text_x = bx + (bw - name_text.get_width()) // 2
            text_y = by + bh + (2 * SCALE)
            
            # Sombra del texto
            shadow = font.render(self.name, True, (0, 0, 0))
            surface.blit(shadow, (text_x + 2, text_y + 2)) # Sombra en diagonal perfecta
            surface.blit(name_text, (text_x, text_y))

    def update(self, dt, blocks=None, player_rect=None):
        self.anim_timer += dt
        anim_finished = False
        
        if self.anim_timer >= self.anim_speed:
            self.anim_timer = 0
            self.frame_index += 1
            if self.frame_index >= len(self.animations[self.state]):
                self.frame_index = 0
                anim_finished = True # La animación dio una vuelta completa
            self.image = self.animations[self.state][self.frame_index]
            
        if not self.talked or self.is_interacting:
            self.state = 'Idle'
            return
            
        if self.state != 'Idle':
            if anim_finished:
                self.state = 'Idle'
                self.state_timer = random.uniform(0.8, 1.8) 
        else:
            self.state_timer -= dt
            if self.state_timer <= 0:
                self.frame_index = 0
                if self.name == 'GiantRacoon':
                    self.state = random.choice(['Charge', 'Attack', 'Jump'])
                elif self.name == 'GiantBamboo':
                    self.state = random.choice(['Walk', 'Attack', 'Charge'])

        if self.state != 'Idle' and player_rect:
            dx = player_rect.centerx - self.rect.centerx
            dy = player_rect.centery - self.rect.centery
            dist = math.hypot(dx, dy)
            
            if dist > 0:
                if dist < 5: dist = 1
                
                if self.name == 'GiantRacoon':
                    if self.state == 'Charge':
                        self.rect.x += (dx/dist) * self.speed * 3.5
                        self.rect.y += (dy/dist) * self.speed * 3.5
                    elif self.state == 'Jump':
                        self.rect.x += (dx/dist) * self.speed * 2.0
                        self.rect.y += (dy/dist) * self.speed * 2.0
                    elif self.state == 'Attack' and dist > 40:
                        self.rect.x += (dx/dist) * self.speed * 1.5
                        self.rect.y += (dy/dist) * self.speed * 1.5
                        
                elif self.name == 'GiantBamboo':
                    if self.state == 'Walk':
                        self.rect.x += (dx/dist) * self.speed * 1.5
                        self.rect.y += (dy/dist) * self.speed * 1.5
                    elif self.state == 'Charge':
                        self.rect.x += (dx/dist) * self.speed * 2.5
                        self.rect.y += (dy/dist) * self.speed * 2.5
                    elif self.state == 'Attack' and dist > 50:
                        self.rect.x += (dx/dist) * self.speed * 1.2
                        self.rect.y += (dy/dist) * self.speed * 1.2
                        
        if self.rect.left < 0: self.rect.left = 0
        if self.rect.right > MAP_PIXEL_WIDTH: self.rect.right = MAP_PIXEL_WIDTH
        if self.rect.top < 0: self.rect.top = 0
        if self.rect.bottom > MAP_PIXEL_HEIGHT: self.rect.bottom = MAP_PIXEL_HEIGHT

class ChestTileset:
    def __init__(self):
        self.tiles = []
        for i in range(1, 4):
            path = f'Chests/Chest{i}.png'
            try:
                sheet = pygame.image.load(path).convert_alpha()
                w = sheet.get_width() // 2
                h = sheet.get_height()
                img = pygame.Surface((w, h), pygame.SRCALPHA)
                img.blit(sheet, (0, 0), (0, 0, w, h))
                self.tiles.append(pygame.transform.scale(img, (w * SCALE, h * SCALE)))
            except pygame.error:
                img = pygame.Surface((TILE_SIZE * SCALE, TILE_SIZE * SCALE), pygame.SRCALPHA)
                img.fill((150, 100, 50, 200))
                self.tiles.append(img)

class ChestEntity(pygame.sprite.Sprite):
    def __init__(self, x, y, chest_type, grid_x, grid_y, map_data):
        super().__init__()
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.map_data = map_data
        self.chest_type = chest_type
        
        self.frames = []
        path = f'Chests/Chest{chest_type + 1}.png'
        try:
            sheet = pygame.image.load(path).convert_alpha()
            w = sheet.get_width() // 2
            h = sheet.get_height()
            for i in range(2):
                img = pygame.Surface((w, h), pygame.SRCALPHA)
                img.blit(sheet, (0, 0), (i * w, 0, w, h))
                self.frames.append(pygame.transform.scale(img, (w * SCALE, h * SCALE)))
        except pygame.error:
            for _ in range(2):
                img = pygame.Surface((TILE_SIZE * SCALE, TILE_SIZE * SCALE))
                img.fill((150, 100, 50))
                self.frames.append(img)

        chest_info = self.map_data.get('chest_data', {}).get(f"{self.grid_x},{self.grid_y}", {})
        self.opened = chest_info.get('opened', False)
        self.loot_id = chest_info.get('loot_id', -1)
        
        self.image = self.frames[1] if self.opened else self.frames[0]
        self.rect = self.image.get_rect(topleft=(x, y))

    def open_chest(self):
        self.opened = True
        self.image = self.frames[1]
        key = f"{self.grid_x},{self.grid_y}"
        if 'chest_data' not in self.map_data:
            self.map_data['chest_data'] = {}
        if key not in self.map_data['chest_data']:
            self.map_data['chest_data'][key] = {}
        self.map_data['chest_data'][key]['opened'] = True


class Player(pygame.sprite.Sprite):
    def __init__(self, sheet, map_data):
        super().__init__()
        self.sheet = sheet
        self.map_data = map_data 
        
        self.animations_idle = {
            'down':  [self.sheet.get_image(f, 0, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4)],
            'up':    [self.sheet.get_image(f, 1, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4)],
            'left':  [self.sheet.get_image(f, 2, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4)],
            'right': [self.sheet.get_image(f, 3, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4)],
        }
        
        self.animations_walk = {
            'down':  [self.sheet.get_image(f, 0, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4, 8)],
            'up':    [self.sheet.get_image(f, 1, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4, 8)],
            'left':  [self.sheet.get_image(f, 2, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4, 8)],
            'right': [self.sheet.get_image(f, 3, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4, 8)],
        }

        self.animations_attack = {
            'down':  [self.sheet.get_image(f, 4, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4)],
            'up':    [self.sheet.get_image(f, 5, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4)],
            'left':  [self.sheet.get_image(f, 6, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4)],
            'right': [self.sheet.get_image(f, 7, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(4)],
        }

        pickup_frames = [
            self.sheet.get_image(13, 6, SPRITE_WIDTH, SPRITE_HEIGHT),
            self.sheet.get_image(14, 6, SPRITE_WIDTH, SPRITE_HEIGHT),
            self.sheet.get_image(13, 7, SPRITE_WIDTH, SPRITE_HEIGHT),
            self.sheet.get_image(14, 7, SPRITE_WIDTH, SPRITE_HEIGHT) 
        ]
        
        self.animations_pickup = {
            'down':  pickup_frames,
            'up':    pickup_frames,
            'left':  pickup_frames,
            'right': pickup_frames,
        }

        self.animations_roll = {
            'down':  [self.sheet.get_image(f, 4, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(6, 9)],
            'up':    [self.sheet.get_image(f, 5, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(6, 9)],
            'left':  [self.sheet.get_image(f, 6, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(6, 9)],
            'right': [self.sheet.get_image(f, 7, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(6, 9)],
        }

        self.animations_push = {
            'down':  [self.sheet.get_image(f, 4, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(9, 13)],
            'up':    [self.sheet.get_image(f, 5, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(9, 13)],
            'left':  [self.sheet.get_image(f, 6, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(9, 13)],
            'right': [self.sheet.get_image(f, 7, SPRITE_WIDTH, SPRITE_HEIGHT) for f in range(9, 13)],
        }
        
        self.pushing = False
        self.push_dir = None
        self.pushed_block = None
        
        self.rolling = False
        self.roll_speed = 9      
        self.roll_duration = 0.3 
        self.roll_timer = 0.0
        
        self.picking_up = False
        self.pickup_timer = 0.0
        self.pickup_duration = 1.0  
        self.pickup_frame_speed = 0.1 
        self.pickup_item_image = None
        
        self.direction = 'down'
        self.frame_index = 0
        self.image = self.animations_idle[self.direction][self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center = (MAP_PIXEL_WIDTH // 2, MAP_PIXEL_HEIGHT // 2)
        
        self.speed = 4
        self.walking = False
        self.animation_speed = 0.15 
        self.animation_timer = 0

        self.max_hp_quarters = 12 
        self.current_hp_quarters = 12
        self.invulnerable_timer = 0.0

        self.inventory = {} 

        self.current_weapon = 'Katana'
        self.weapon_sheet = SpriteSheet(f'Weapon/{self.current_weapon}.png')
        self.ws = self.weapon_sheet.sheet.get_width() // 4 
        
        self.weapon_anims = {
            'down':  [self.weapon_sheet.get_image(f, 0, self.ws, self.ws) for f in range(4)],
            'up':    [self.weapon_sheet.get_image(f, 1, self.ws, self.ws) for f in range(4)],
            'left':  [self.weapon_sheet.get_image(f, 2, self.ws, self.ws) for f in range(4)],
            'right': [self.weapon_sheet.get_image(f, 3, self.ws, self.ws) for f in range(4)],
        }
        
        self.attacking = False
        self.attack_hit = False 
        self.attack_frame = 0
        self.attack_speed = 0.06 
        self.weapon_image = None
        self.weapon_offset = (0, 0)
        self.attack_cooldown_timer = 0.0
        self.roll_cooldown_timer = 0.0

    def start_push(self, direction, block):
        self.pushing = True
        self.push_dir = direction
        self.pushed_block = block
        
        if direction in ['left', 'right']:
            self.rect.centery = block.rect.centery
        elif direction in ['up', 'down']:
            self.rect.centerx = block.rect.centerx

        self.push_offset_x = self.rect.x - block.rect.x
        self.push_offset_y = self.rect.y - block.rect.y
        
        separacion = 3 * SCALE
        if direction == 'right':
            self.push_offset_x -= separacion
        elif direction == 'left':
            self.push_offset_x += separacion
        
        self.walking = False
        self.attacking = False
        self.rolling = False
        self.picking_up = False
        
        self.frame_index = 0
        self.image = self.animations_push[self.direction][0]

    def _move_and_collide(self, dx, dy, blocks, npcs, monsters):
        if dx != 0:
            self.rect.x += dx
            collided = self.check_collision(self.rect)
            hit_block = None
            
            if not collided and blocks:
                hb = self.get_hitbox()
                for b in blocks:
                    if hb.colliderect(b.rect.inflate(-4, -4)): 
                        collided = True
                        hit_block = b
                        break
                        
            if collided:
                self.rect.x -= dx
                if hit_block and not hit_block.moving and not self.pushing and self.direction in ['left', 'right']:
                    if hit_block.can_move(self.direction, blocks, npcs, monsters):
                        hit_block.start_move(self.direction)
                        self.start_push(self.direction, hit_block)
        
        if dy != 0 and not self.pushing:
            self.rect.y += dy
            collided = self.check_collision(self.rect)
            hit_block = None
            
            if not collided and blocks:
                hb = self.get_hitbox()
                for b in blocks:
                    if hb.colliderect(b.rect.inflate(-4, -4)):
                        collided = True
                        hit_block = b
                        break
                        
            if collided:
                self.rect.y -= dy
                if hit_block and not hit_block.moving and not self.pushing and self.direction in ['up', 'down']:
                    if hit_block.can_move(self.direction, blocks, npcs, monsters):
                        hit_block.start_move(self.direction)
                        self.start_push(self.direction, hit_block)

    def end_pickup(self):
        self.picking_up = False
        self.pickup_item_image = None
        self.image = self.animations_idle[self.direction][0]

    def start_pickup(self, item_image):
        self.picking_up = True
        self.pickup_item_image = item_image
        self.pickup_timer = 0.0
        self.frame_index = 0
        self.walking = False
        self.attacking = False
        self.image = self.animations_pickup['down'][0]

    def get_hitbox(self):
        hb = pygame.Rect(0, 0, 24, 30)
        hb.centerx = self.rect.centerx
        hb.centery = self.rect.centery + 3
        return hb

    def take_damage(self, quarters):
        if self.invulnerable_timer <= 0:
            self.current_hp_quarters -= quarters
            if self.current_hp_quarters < 0:
                self.current_hp_quarters = 0
            self.invulnerable_timer = 1.0 

    def check_collision(self, test_rect):
        hitbox = pygame.Rect(0, 0, 32, 32) 
        hitbox.centerx = test_rect.centerx
        hitbox.centery = test_rect.centery + 10  
        
        grid_size = TILE_SIZE * SCALE
        for pt in [hitbox.topleft, hitbox.topright, hitbox.bottomleft, hitbox.bottomright, hitbox.center]:
            gx = pt[0] // grid_size
            gy = pt[1] // grid_size
            if 0 <= gx < MAP_WIDTH and 0 <= gy < MAP_HEIGHT:
                if self.map_data['collision'][gy][gx] == 1:
                    return True
        return False

    def update(self, dt, blocks=None, npcs=None, monsters=None, has_sword=False):
        keys = pygame.key.get_pressed()
        
        if self.invulnerable_timer > 0:
            self.invulnerable_timer -= dt
        if self.attack_cooldown_timer > 0:
            self.attack_cooldown_timer -= dt
        if self.roll_cooldown_timer > 0:
            self.roll_cooldown_timer -= dt

        if self.picking_up:
            self.pickup_timer += dt
            
            frames = self.animations_pickup['down']
            last_frame_index = len(frames) - 1
            
            if self.frame_index < last_frame_index:
                if self.pickup_timer > (self.frame_index + 1) * self.pickup_frame_speed:
                    self.frame_index += 1
            
            self.image = frames[self.frame_index]
            return

        if self.pushing:
            # 1. El jugador calca la posición de la caja
            self.rect.x = self.pushed_block.rect.x + self.push_offset_x
            self.rect.y = self.pushed_block.rect.y + self.push_offset_y

            # 2. Animación sincronizada
            dist_x = abs(self.pushed_block.rect.x - self.pushed_block.target_x)
            dist_y = abs(self.pushed_block.rect.y - self.pushed_block.target_y)
            dist_remaining = dist_x + dist_y
            total_dist = TILE_SIZE * SCALE
            
            progress = 1.0 - (dist_remaining / total_dist)
            # Aseguramos que progress no se salga de los límites por decimales
            if progress < 0: progress = 0
            if progress > 1: progress = 1
            
            frames = self.animations_push[self.direction]
            frame_idx = int(progress * len(frames))
            if frame_idx >= len(frames): 
                frame_idx = len(frames) - 1
                
            self.image = frames[frame_idx]

            if not self.pushed_block.moving:
                # Comprobamos si sigues manteniendo la misma dirección
                keys = pygame.key.get_pressed()
                continue_push = False
                
                if self.push_dir == 'up' and keys[pygame.K_w]: continue_push = True
                elif self.push_dir == 'down' and keys[pygame.K_s]: continue_push = True
                elif self.push_dir == 'left' and keys[pygame.K_a]: continue_push = True
                elif self.push_dir == 'right' and keys[pygame.K_d]: continue_push = True
                
                if continue_push and self.pushed_block.can_move(self.push_dir, blocks, npcs, monsters):
                    self.pushed_block.start_move(self.push_dir)
                else:
                    self.pushing = False
                
            return
        
        if self.rolling:
            self.roll_timer += dt
            
            frames = self.animations_roll[self.direction]
            progress = self.roll_timer / self.roll_duration
            frame_idx = int(progress * len(frames))
            
            if frame_idx >= len(frames):
                frame_idx = len(frames) - 1
                
            self.image = frames[frame_idx]
            
            dx, dy = 0, 0
            if self.direction == 'up': dy -= self.roll_speed
            elif self.direction == 'down': dy += self.roll_speed
            elif self.direction == 'left': dx -= self.roll_speed
            elif self.direction == 'right': dx += self.roll_speed
            
            # Al rodar no empujamos bloques, solo chocamos como paredes
            if dx != 0:
                self.rect.x += dx
                if self.check_collision(self.rect) or (blocks and any(self.get_hitbox().colliderect(b.rect) for b in blocks)):
                    self.rect.x -= dx 

            if dy != 0:
                self.rect.y += dy
                if self.check_collision(self.rect) or (blocks and any(self.get_hitbox().colliderect(b.rect) for b in blocks)):
                    self.rect.y -= dy 
            
            if self.roll_timer >= self.roll_duration:
                self.rolling = False
                self.image = self.animations_idle[self.direction][0]
                
            return

        if keys[pygame.K_SPACE] and not self.attacking and has_sword and self.attack_cooldown_timer <= 0:
            self.attacking = True
            self.attack_hit = False 
            self.attack_frame = 0
            self.animation_timer = 0
            self.walking = False 
            self.attack_cooldown_timer = 0.35 
            
            self.weapon_image = self.weapon_anims[self.direction][0]
            self.image = self.animations_attack[self.direction][0]
            
            offset_x = (self.rect.width - self.weapon_image.get_width()) // 2
            offset_y = (self.rect.height - self.weapon_image.get_height()) // 2
            
            if self.direction == 'down': offset_y
            elif self.direction == 'up': offset_y
            elif self.direction == 'left': offset_x
            elif self.direction == 'right': offset_x
                
            self.weapon_offset = (offset_x, offset_y)

        if keys[pygame.K_LSHIFT] and self.walking and not self.rolling and not self.attacking and self.roll_cooldown_timer <= 0:
            self.rolling = True
            self.roll_timer = 0.0
            self.roll_cooldown_timer = 0.6
            self.invulnerable_timer = self.roll_duration 
            self.attacking = False
            self.weapon_image = None

        if self.attacking:
            self.animation_timer += dt
            if self.animation_timer >= self.attack_speed:
                self.animation_timer = 0
                self.attack_frame += 1
                if self.attack_frame >= 4:
                    self.attacking = False
                    self.weapon_image = None
                    self.image = self.animations_idle[self.direction][0] 
                else:
                    self.weapon_image = self.weapon_anims[self.direction][self.attack_frame]
                    self.image = self.animations_attack[self.direction][self.attack_frame]
            return

        was_walking = self.walking
        old_direction = self.direction
        
        self.walking = False
        dx, dy = 0, 0

        if keys[pygame.K_w]:
            dy -= self.speed
            self.direction = 'up'
            self.walking = True
        if keys[pygame.K_s]:
            dy += self.speed
            self.direction = 'down'
            self.walking = True
        if keys[pygame.K_a]:
            dx -= self.speed
            self.direction = 'left'
            self.walking = True
        if keys[pygame.K_d]:
            dx += self.speed
            self.direction = 'right'
            self.walking = True

        if dx != 0 and dy != 0:
            dx = round(dx * 0.7071)
            dy = round(dy * 0.7071)

        self._move_and_collide(dx, dy, blocks, npcs, monsters)

        if not self.pushing:
            if was_walking != self.walking or old_direction != self.direction:
                self.frame_index = 0
                self.animation_timer = 0 
                self.image = self.animations_walk[self.direction][0] if self.walking else self.animations_idle[self.direction][0]

            self.animation_timer += dt
            if self.animation_timer >= self.animation_speed:
                self.animation_timer = 0
                if self.walking:
                    self.frame_index = (self.frame_index + 1) % len(self.animations_walk[self.direction])
                    self.image = self.animations_walk[self.direction][self.frame_index]
                else:
                    self.frame_index = (self.frame_index + 1) % len(self.animations_idle[self.direction])
                    self.image = self.animations_idle[self.direction][self.frame_index]


class LeafParticle(pygame.sprite.Sprite):
    def __init__(self, frames, start_x, start_y):
        super().__init__()
        self.frames = frames
        self.frame_index = random.randint(0, len(self.frames) - 1)
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(topleft=(start_x, start_y)) 
        self.exact_x = float(start_x)
        self.exact_y = float(start_y)
        self.speed_y = random.uniform(15.0, 30.0) 
        self.speed_x = random.uniform(10.0, 30.0)
        
        self.anim_timer = 0
        self.anim_speed = random.uniform(0.1, 0.2)

    def update(self, dt):
        self.anim_timer += dt
        if self.anim_timer >= self.anim_speed:
            self.anim_timer = 0
            self.frame_index = (self.frame_index + 1) % len(self.frames)
            self.image = self.frames[self.frame_index]

        self.exact_x += self.speed_x * dt
        self.exact_y += self.speed_y * dt

        # Efecto bucle: si sale por debajo, reaparece arriba
        if self.exact_y > MAP_PIXEL_HEIGHT + 20:
            self.exact_y = random.uniform(-50, -10)
            self.exact_x = random.uniform(-100, MAP_PIXEL_WIDTH) 

        if self.exact_x > MAP_PIXEL_WIDTH + 20:
            self.exact_x = -20

        self.rect.topleft = (round(self.exact_x), round(self.exact_y))


class Game:
    def __init__(self):
        pygame.mixer.pre_init(44100, -16, 2, 512) 
        pygame.init()
        pygame.font.init()
        
        self.music_vol = 0.5
        self.sfx_vol = 0.5
        self.npc_vol = 0.5

        if os.path.exists('settings.json'):
            try:
                with open('settings.json', 'r') as f:
                    saved_settings = json.load(f)
                    self.music_vol = saved_settings.get('music_vol', 0.5)
                    self.sfx_vol = saved_settings.get('sfx_vol', 0.5)
                    self.npc_vol = saved_settings.get('npc_vol', 0.5)
            except (json.JSONDecodeError, IOError):
                print("Error al leer settings.json. Usando valores por defecto.")
                
        self.current_music = None
        self.dragging_slider = None
        self.last_chars_drawn = 0
        
        def load_sfx(base_path):
            for ext in ['.ogg', '.mp3', '.wav']:
                full_path = f"{base_path}{ext}"
                if os.path.exists(full_path):
                    try:
                        return pygame.mixer.Sound(full_path)
                    except pygame.error:
                        continue # Si el archivo está corrupto, prueba el siguiente
            print(f"Advertencia: No se encontró el sonido {base_path} (.ogg, .mp3, .wav)")
            return None
            
        self.sfx_steps = []
        for i in range(1, 6):
            self.sfx_steps.append(load_sfx(f'Audio/Sounds/step{i}'))
            
        self.sfx_sword = load_sfx('Audio/Sounds/sword')
        self.sfx_hit = load_sfx('Audio/Sounds/hit')
        self.sfx_item = load_sfx('Audio/Sounds/item')
        self.sfx_roll = load_sfx('Audio/Sounds/roll')
        self.sfx_chest = load_sfx('Audio/Sounds/chest')
        self.sfx_voices = []
        for i in range(1, 11):
            self.sfx_voices.append(load_sfx(f'Audio/Sounds/Voice/Voice{i}'))
            
        self.npc_voices = self.load_npc_voices()
        self.faceset_cache = {}
        
        self.screen = pygame.display.set_mode((MAP_PIXEL_WIDTH, MAP_PIXEL_HEIGHT))
        pygame.display.set_caption("Kegare no Kuni V1.0.1")
        self.clock = pygame.time.Clock()
        self.clipboard_room = None
        
        self.layer_names = [
            'water', 'floor', 'floor_detail', 'interior_floor', 'field', 'desert', 'relief_base', 
            'nature', 'village', 'house', 'interior', 'bed', 'camp', 'dungeon', 'element', 'relief', 
            'tower', 'block', 'item', 'chest', 'npc', 'animal', 'monster', 'boss'
        ]
        
        self.tilesets = {
            'water': Tileset('Backgrounds/TilesetWater.png'),
            'floor': Tileset('Backgrounds/TilesetFloor.png'),
            'floor_detail': Tileset('Backgrounds/TilesetFloorDetail.png'),
            'interior_floor': Tileset('Backgrounds/TilesetInteriorFloor.png'),
            'field': Tileset('Backgrounds/TilesetField.png'),             
            'desert': Tileset('Backgrounds/TilesetDesert.png'),           
            'relief_base': Tileset('Backgrounds/TilesetRelief.png'),      
            'nature': Tileset('Backgrounds/TilesetNature.png'),
            'village': Tileset('Backgrounds/TilesetVillageAbandoned.png'),
            'house': Tileset('Backgrounds/TilesetHouse.png'),
            'interior': Tileset('Backgrounds/TilesetInterior.png'),
            'bed': Tileset('Backgrounds/tileset_bed.png'),                
            'camp': Tileset('Backgrounds/tileset_camp.png'),              
            'dungeon': Tileset('Backgrounds/TilesetDungeon.png'),         
            'element': Tileset('Backgrounds/TilesetElement.png'),         
            'relief': Tileset('Backgrounds/TilesetReliefDetail.png'),     
            'tower': Tileset('Backgrounds/TilesetTowers.png'),            
            'block': Tileset('Backgrounds/TilesetElement.png'),
            'item': ItemTileset('Items', ALL_ITEMS),
            'chest': ChestTileset(),
            'npc': EntityTileset('Character', NPC_LIST),
            'animal': EntityTileset('Animals', ANIMAL_LIST),
            'monster': EntityTileset('Monster', MONSTER_LIST),
            'boss': BossTileset(BOSS_LIST)
        }

        try:
            raw_life_bar = pygame.image.load('Ui/Receptacle/LifeBarMiniUnder.png').convert_alpha()
            self.enemy_life_bar_img = pygame.transform.scale(raw_life_bar, (raw_life_bar.get_width() * SCALE, raw_life_bar.get_height() * SCALE))
        except pygame.error:
            print("No se encontró 'Ui/Receptacle/LifeBarMiniUnder.png'.")
            self.enemy_life_bar_img = None

        self.heart_frames = []
        try:
            h_sheet = pygame.image.load('Ui/Receptacle/Heart.png').convert_alpha()
            hw = h_sheet.get_width() // 5
            hh = h_sheet.get_height()
            
            for i in range(5):
                img = pygame.Surface((hw, hh), pygame.SRCALPHA)
                img.blit(h_sheet, (0, 0), (i * hw, 0, hw, hh))
                self.heart_frames.append(pygame.transform.scale(img, (hw * SCALE, hh * SCALE)))
        except pygame.error:
            print("No se encontró 'Ui/Receptacle/Heart.png'.")
        
        self.bubble_frames = []
        try:
            b_sheet = pygame.image.load('Ui/Dialog/DialogInfo.png').convert_alpha()
            bw = b_sheet.get_width() // 4
            bh = b_sheet.get_height()
            for i in range(4):
                img = pygame.Surface((bw, bh), pygame.SRCALPHA)
                img.blit(b_sheet, (0, 0), (i * bw, 0, bw, bh))
                self.bubble_frames.append(pygame.transform.scale(img, (bw * SCALE, bh * SCALE)))
        except pygame.error:
            print("No se encontró 'Ui/Dialog/DialogInfo.png'.")

        self.in_dialogue = False
        self.dialogue_text = []
        self.dialogue_page = 0
        self.interacting_npc = None

        self.dialogue_char_index = 0.0
        self.dialogue_speed = 45.0
        self.dialogue_finished = False
        
        self.arrow_timer = 0.0
        self.arrow_offset_y = 0.0

        try:
            raw_box = pygame.image.load('Ui/Dialog/DialogBoxFaceset.png').convert_alpha()
            w = raw_box.get_width() * SCALE
            h = raw_box.get_height() * SCALE
            self.dialogue_box_img = pygame.transform.scale(raw_box, (w, h))
        except pygame.error:
            print("No se encontró 'Ui/Dialog/DialogBoxFaceset.png'.")
            self.dialogue_box_img = None

        try:
            raw_face_box = pygame.image.load('Ui/Dialog/FacesetBox.png').convert_alpha()
            self.faceset_box_img = pygame.transform.scale(raw_face_box, (raw_face_box.get_width() * SCALE, raw_face_box.get_height() * SCALE))
        except pygame.error:
            print("No se encontró 'Ui/Dialog/FacesetBox.png'.")
            self.faceset_box_img = None

        try:
            raw_arrow = pygame.image.load('Ui/Arrow.png').convert_alpha()
            self.arrow_img = pygame.transform.scale(raw_arrow, (raw_arrow.get_width() * SCALE, raw_arrow.get_height() * SCALE))
        except pygame.error:
            print("No se encontró 'Ui/Arrow.png'.")
            self.arrow_img = None

        self.game_events = {'boss1_dead': False, 'boss2_dead': False, 'espada_inicio': False, 'puente_abierto': False}
        self.npc_progress = {}
        self.npc_dialogues = self.load_dialogues()
        self.npc_names = self.load_npc_names()
        self.map_events = self.load_map_events()
        
        self.map_file = 'map_data.json'
        self.rooms = self.load_map() 
        self.room_x = -1
        self.room_y = 0
        
        self.player_sheet = SpriteSheet('Character/player.png')
        self.player = Player(self.player_sheet, self.get_room(self.room_x, self.room_y))
        
        if hasattr(self, 'player_start_state') and self.player_start_state:
            self.room_x = self.player_start_state.get("room_x", 0)
            self.room_y = self.player_start_state.get("room_y", 0)
            self.player.map_data = self.get_room(self.room_x, self.room_y)
            self.player.rect.centerx = self.player_start_state.get("x", MAP_PIXEL_WIDTH // 2)
            self.player.rect.centery = self.player_start_state.get("y", MAP_PIXEL_HEIGHT // 2)
            self.player.current_hp_quarters = self.player_start_state.get("hp", self.player.max_hp_quarters)
            self.player.inventory = self.player_start_state.get("inventory", {})

        self.all_sprites = pygame.sprite.Group(self.player)
        self.last_selected_item = 0
        
        self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
        self.old_npcs = pygame.sprite.Group() 

        self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
        self.old_animals = pygame.sprite.Group()
        
        self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
        self.old_monsters = pygame.sprite.Group()

        self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
        self.old_bosses = pygame.sprite.Group()

        self.items = self.get_items_for_room(self.room_x, self.room_y)
        self.old_items = pygame.sprite.Group()

        self.chests = self.get_chests_for_room(self.room_x, self.room_y)
        self.old_chests = pygame.sprite.Group()

        self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)
        self.old_blocks = pygame.sprite.Group()

        self.checkpoint = {
            'rx': self.room_x,
            'ry': self.room_y,
            'x': self.player.rect.centerx,
            'y': self.player.rect.centery
        }

        self.edit_mode = False
        self.active_layer_index = 1 
        self.active_layer = self.layer_names[self.active_layer_index]
        self.selected_tile_index = 0
        self.ui_scroll = 0
        
        self.brush_collision = False 
        self.brush_over = False 
        self.door_mode = 0 
        self.door_origin = None 
        
        self.col_surf = pygame.Surface((TILE_SIZE * SCALE, TILE_SIZE * SCALE), pygame.SRCALPHA)
        self.col_surf.fill((255, 0, 0, 100)) 
        
        self.over_surf = pygame.Surface((TILE_SIZE * SCALE, TILE_SIZE * SCALE), pygame.SRCALPHA)
        self.over_surf.fill((0, 0, 255, 100)) 
        
        self.brush_under = False
        self.under_surf = pygame.Surface((TILE_SIZE * SCALE, TILE_SIZE * SCALE), pygame.SRCALPHA)
        self.under_surf.fill((0, 255, 255, 100)) # Color celeste translúcido
        
        self.door_surf = pygame.Surface((TILE_SIZE * SCALE, TILE_SIZE * SCALE), pygame.SRCALPHA)
        self.door_surf.fill((255, 0, 255, 100)) 

        self.transitioning = False
        self.trans_dir = ''
        self.trans_progress = 0.0
        self.old_room_x = 0
        self.old_room_y = 0

        self.show_inventory = False
        self.show_map = False
        
        try:
            raw_panel = pygame.image.load('Ui/Theme/Theme Wood/nine_path_panel.png').convert_alpha()
            self.ui_panel_img = pygame.transform.scale(raw_panel, (raw_panel.get_width() * SCALE, raw_panel.get_height() * SCALE))
        except pygame.error:
            print("No se encontró 'nine_path_panel.png'.")
            self.ui_panel_img = None

        try:
            raw_panel_interior = pygame.image.load('Ui/Theme/Theme Wood/nine_path_panel_interior.png').convert_alpha()
            self.ui_panel_interior_img = pygame.transform.scale(raw_panel_interior, (raw_panel_interior.get_width() * SCALE, raw_panel_interior.get_height() * SCALE))
        except pygame.error:
            print("No se encontró 'nine_path_panel_interior.png'.")
            self.ui_panel_interior_img = None

        self.btn_images = {}
        for state in ['normal', 'hover', 'pressed']:
            try:
                raw_btn = pygame.image.load(f'Ui/Theme/Theme Wood/button_{state}.png').convert_alpha()
                self.btn_images[state] = pygame.transform.scale(raw_btn, (raw_btn.get_width() * SCALE, raw_btn.get_height() * SCALE))
            except pygame.error:
                print(f"No se encontró 'button_{state}.png'.")
                self.btn_images[state] = None

        self.item_images_dict = {}
        for item_id, (folder, name) in enumerate(ALL_ITEMS):
            self.item_images_dict[name] = self.tilesets['item'].item_frames[item_id][0]

        self.leaf_frames = {'Pink': [], 'Green': []}
        for color in ['Pink', 'Green']:
            try:
                sheet = pygame.image.load(f'FX/Particle/Leaf{color}.png').convert_alpha()
                w = sheet.get_width() // 6
                h = sheet.get_height()
                for i in range(6):
                    img = pygame.Surface((w, h), pygame.SRCALPHA)
                    img.blit(sheet, (0, 0), (i * w, 0, w, h))
                    self.leaf_frames[color].append(pygame.transform.scale(img, (w * SCALE, h * SCALE)))
            except (pygame.error, FileNotFoundError):
                print(f"Falta spritesheet: FX/Particle/Leaf{color}.png. La sala no tendrá este color de hoja.")

        self.particles_group = pygame.sprite.Group()
        self.old_particles_group = pygame.sprite.Group()
        self.setup_particles()

        try:
            raw_shadow = pygame.image.load('Character/shadow.png').convert_alpha()
            self.shadow_img = pygame.transform.scale(raw_shadow, (raw_shadow.get_width() * SCALE, raw_shadow.get_height() * SCALE))
        except pygame.error:
            print("No se encontró 'Character/shadow.png'.")
            self.shadow_img = None

        self.game_state = 'MAIN_MENU' # Estados: MAIN_MENU, SLOT_MENU, CONFIRM_DELETE, EXTRAS_MENU, CREDITS, PLAYING, CINEMATIC
        self.fade_alpha = 255.0       
        self.fade_dir = -1            
        self.next_state = None
        self.next_action = None
        self.current_slot = 1
        self.slot_to_delete = None
        
        self.cinematic_timer = 0.0
        self.cinematic_quotes = [
            "Solo cuando el último árbol haya muerto,",
            "y el último río haya sido envenenado,",
            "y el último pez haya sido capturado,",
            "nos daremos cuenta de que no podemos comer dinero.",
            "— Proverbio Cree"
        ]
        
        self.credits_y = MAP_PIXEL_HEIGHT
        self.credits_text = [
            "KEGARE NO KUNI",
            "",
            "Desarrollado y Diseñado por:",
            "David Herrera Gomez",
            "Estudiante de Ingeniería Informática",
            "",
            "AssetPack de pixelboy",
            "Agradecimientos Especiales a:",
            "Universidad Carlos III de Madrid",
            "",
            "Gracias por jugar"
        ]
        
        self.fade_surf = pygame.Surface((MAP_PIXEL_WIDTH, MAP_PIXEL_HEIGHT))
        self.fade_surf.fill((0, 0, 0))

        self.update_sfx_volumes()
        self.play_music('1 - Adventure Begin')
    
        self.menu_room_x = 5
        self.menu_room_y = -3
        
        self.menu_blocks = self.get_blocks_for_room(self.menu_room_x, self.menu_room_y)
        self.menu_chests = self.get_chests_for_room(self.menu_room_x, self.menu_room_y)
        self.menu_particles = pygame.sprite.Group()
        
        room_data = self.get_room(self.menu_room_x, self.menu_room_y)
        p_type = room_data.get('particle', 0)
        frames = None
        if p_type == 1: frames = self.leaf_frames['Pink']
        elif p_type == 2: frames = self.leaf_frames['Green']
        if frames:
            for _ in range(15):
                x = random.uniform(-100, MAP_PIXEL_WIDTH + 100)
                y = random.uniform(-50, MAP_PIXEL_HEIGHT)
                self.menu_particles.add(LeafParticle(frames, x, y))

        font_path = 'Ui/Font/DePixelHalbfett.ttf'
        
        try:
            self.font = pygame.font.Font(font_path, 6 * SCALE)
            self.title_font = pygame.font.Font(font_path, 16 * SCALE) 
            self.small_font = pygame.font.Font(font_path, 4 * SCALE)  
            self.dialogue_font = pygame.font.Font(font_path, 5 * SCALE) 
            self.name_font = pygame.font.Font(font_path, 6 * SCALE)     
            self.npc_name_font = pygame.font.Font(font_path, 5 * SCALE)
            
        except FileNotFoundError:
            print(f"Advertencia: No se encontró '{font_path}'. Cargando fuentes del sistema por defecto.")
            self.font = pygame.font.SysFont(None, 24)
            self.title_font = pygame.font.SysFont("Arial", 70, bold=True)
            self.small_font = pygame.font.SysFont("Arial", 16)
            self.dialogue_font = pygame.font.SysFont("Courier New", 6 * SCALE, bold=True)
            self.name_font = pygame.font.SysFont("Courier New", 6 * SCALE, bold=True)
            self.npc_name_font = pygame.font.SysFont("Courier New", 5 * SCALE, bold=True)

    def save_settings(self):
        settings_data = {
            'music_vol': self.music_vol,
            'sfx_vol': self.sfx_vol,
            'npc_vol': self.npc_vol
        }
        try:
            with open('settings.json', 'w') as f:
                json.dump(settings_data, f)
        except IOError:
            print("No se pudieron guardar los ajustes.")

    def update_sfx_volumes(self):
        for step_snd in self.sfx_steps:
            if step_snd: 
                step_snd.set_volume(self.sfx_vol * 0.4) 
                
        if self.sfx_sword: self.sfx_sword.set_volume(self.sfx_vol)
        if self.sfx_hit: self.sfx_hit.set_volume(self.sfx_vol)
        if self.sfx_item: self.sfx_item.set_volume(self.sfx_vol)
        if self.sfx_roll: self.sfx_roll.set_volume(self.sfx_vol)
        if self.sfx_chest: self.sfx_chest.set_volume(self.sfx_vol)
        
        for voice in self.sfx_voices:
            if voice: 
                voice.set_volume(self.npc_vol)

    def play_music(self, track_name):
        if self.current_music == track_name: return
        
        for ext in ['.ogg', '.mp3', '.wav']:
            path = f'Audio/Musics/{track_name}{ext}'
            if os.path.exists(path):
                try:
                    pygame.mixer.music.load(path)
                    pygame.mixer.music.set_volume(self.music_vol)
                    pygame.mixer.music.play(-1) # -1 significa bucle infinito
                    self.current_music = track_name
                    return
                except pygame.error:
                    continue
                    
        print(f"Advertencia: Falta música Audio/Musics/{track_name} (.ogg, .mp3 o .wav)")

    def wrap_text(self, text, max_width):
        """Divide un texto largo en múltiples líneas para que no exceda max_width."""
        words = text.split(' ')
        lines = []
        current_line = ""

        for word in words:
            test_line = current_line + " " + word if current_line else word
            test_surf = self.dialogue_font.render(test_line, True, (0, 0, 0))
            
            if test_surf.get_width() <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
                
        if current_line:
            lines.append(current_line)
            
        return lines

    def draw_nine_patch(self, surface, image, x, y, width, height):
        if not image: return
        
        cw = 6 * SCALE  
        ch = 6 * SCALE  
        
        src_center_w = image.get_width() - (cw * 2)
        src_center_h = image.get_height() - (ch * 2)
        
        img_w = image.get_width()
        img_h = image.get_height()

        surface.blit(image, (x, y), (0, 0, cw, ch)) 
        surface.blit(image, (x + width - cw, y), (img_w - cw, 0, cw, ch)) 
        surface.blit(image, (x, y + height - ch), (0, img_h - ch, cw, ch)) 
        surface.blit(image, (x + width - cw, y + height - ch), (img_w - cw, img_h - ch, cw, ch)) 
        
        for px in range(x + cw, x + width - cw, src_center_w):
            w_chunk = min(src_center_w, (x + width - cw) - px) 
            surface.blit(image, (px, y), (cw, 0, w_chunk, ch)) 
            surface.blit(image, (px, y + height - ch), (cw, img_h - ch, w_chunk, ch)) 
            
        for py in range(y + ch, y + height - ch, src_center_h):
            h_chunk = min(src_center_h, (y + height - ch) - py)
            surface.blit(image, (x, py), (0, ch, cw, h_chunk)) 
            surface.blit(image, (x + width - cw, py), (img_w - cw, ch, cw, h_chunk)) 
            
        for px in range(x + cw, x + width - cw, src_center_w):
            for py in range(y + ch, y + height - ch, src_center_h):
                w_chunk = min(src_center_w, (x + width - cw) - px)
                h_chunk = min(src_center_h, (y + height - ch) - py)
                surface.blit(image, (px, py), (cw, ch, w_chunk, h_chunk))

    def draw_inventory(self, mx, my):
        # 1. Overlay oscuro y lúgubre para aislar la acción del fondo
        overlay = pygame.Surface((MAP_PIXEL_WIDTH, MAP_PIXEL_HEIGHT), pygame.SRCALPHA)
        overlay.fill((8, 8, 10, 220)) 
        self.screen.blit(overlay, (0, 0))

        # 2. Proporciones Pixel-Perfect (Ensanchamos el panel y reducimos la altura)
        inv_w = 310 * SCALE
        inv_h = 150 * SCALE
        inv_x = (MAP_PIXEL_WIDTH - inv_w) // 2
        inv_y = (MAP_PIXEL_HEIGHT - inv_h) // 2

        # 3. Dibujar Panel Principal
        if self.ui_panel_img:
            self.draw_nine_patch(self.screen, self.ui_panel_img, inv_x, inv_y, inv_w, inv_h)
        else:
            pygame.draw.rect(self.screen, (18, 18, 20), (inv_x, inv_y, inv_w, inv_h))
            pygame.draw.rect(self.screen, (80, 80, 85), (inv_x, inv_y, inv_w, inv_h), SCALE)

        # 4. Título con tipografía gruesa
        title_text = "BOLSA DE VIAJE"
        shadow_surf = self.name_font.render(title_text, True, (0, 0, 0))
        title_surf = self.name_font.render(title_text, True, (240, 240, 240))
        
        tx = inv_x + (inv_w - title_surf.get_width()) // 2
        ty = inv_y + (10 * SCALE)
        self.screen.blit(shadow_surf, (tx + (1 * SCALE), ty + (1 * SCALE)))
        self.screen.blit(title_surf, (tx, ty))
        
        # Línea separadora
        line_y = ty + title_surf.get_height() + (4 * SCALE)
        pygame.draw.line(self.screen, (40, 40, 45), (inv_x + (15 * SCALE), line_y), (inv_x + inv_w - (15 * SCALE), line_y), SCALE)

        # 5. Grid de Slots (Pegado a la izquierda)
        cols, rows = 6, 4
        slot_size = 22 * SCALE
        margin = 4 * SCALE
        
        grid_w = cols * slot_size + (cols - 1) * margin
        grid_h = rows * slot_size + (rows - 1) * margin
        start_x = inv_x + (15 * SCALE) 
        start_y = line_y + (8 * SCALE)
        
        items_list = list(self.player.inventory.items())
        hovered_item_name = None
        hovered_item_img = None 

        for row in range(rows):
            for col in range(cols):
                idx = row * cols + col
                
                sx = start_x + col * (slot_size + margin)
                sy = start_y + row * (slot_size + margin)
                slot_rect = pygame.Rect(sx, sy, slot_size, slot_size)
                
                # Diseño de la Casilla hundida
                pygame.draw.rect(self.screen, (10, 10, 12), slot_rect) 
                pygame.draw.rect(self.screen, (45, 45, 50), slot_rect, SCALE) 
                pygame.draw.line(self.screen, (5, 5, 5), (sx, sy), (sx + slot_size, sy), SCALE)
                pygame.draw.line(self.screen, (5, 5, 5), (sx, sy), (sx, sy + slot_size), SCALE)

                if idx < len(items_list):
                    item_name, count = items_list[idx]
                    img = self.item_images_dict.get(item_name)
                    
                    if img:
                        ix = sx + (slot_size - img.get_width()) // 2
                        iy = sy + (slot_size - img.get_height()) // 2
                        self.screen.blit(img, (ix, iy))
                        
                        count_txt = self.dialogue_font.render(str(count), True, (255, 255, 255))
                        count_shadow = self.dialogue_font.render(str(count), True, (0, 0, 0))
                        
                        cx = sx + slot_size - count_txt.get_width() - (2 * SCALE)
                        cy = sy + slot_size - count_txt.get_height() - (1 * SCALE)
                        
                        self.screen.blit(count_shadow, (cx + SCALE, cy + SCALE))
                        self.screen.blit(count_txt, (cx, cy))

                # 6. Efecto Hover Interactivo
                if slot_rect.collidepoint(mx, my):
                    pygame.draw.rect(self.screen, (240, 240, 240), slot_rect, SCALE) 
                    if idx < len(items_list):
                        hovered_item_name = items_list[idx][0]
                        hovered_item_img = self.item_images_dict.get(hovered_item_name)

        # 7. Placa de Lectura a la DERECHA
        desc_x = start_x + grid_w + (12 * SCALE)
        desc_w = inv_w - grid_w - (42 * SCALE) 
        desc_h = grid_h # Comparte la misma altura que la cuadrícula
        desc_rect = pygame.Rect(desc_x, start_y, desc_w, desc_h)
        
        pygame.draw.rect(self.screen, (5, 5, 6), desc_rect)
        pygame.draw.rect(self.screen, (60, 60, 65), desc_rect, SCALE)

        if hovered_item_name and hovered_item_img:
            item_descriptions = {
                "Katana": "Acero viejo pero afilado. Un arma forjada para resistir el paso del tiempo.",
                "Sword2": "Espada pesada de gran alcance. Cuesta manejarla, pero golpea con fuerza.",
                "Honey": "Miel dulce y pegajosa. Restaura un poco de salud al consumirla.",
                "Fish": "Pescado fresco. Huele a mar y a supervivencia.",
                "Meat": "Un buen trozo de carne. Te mantendrá en pie durante los viajes largos.",
                "Coin2": "Moneda antigua de valor incalculable. Brilla en la oscuridad.",
                "GoldKey": "Una llave dorada de diseño exquisito. ¿Qué secretos abrirá?",
                "SilverKey": "Una llave de plata. Parece encajar en cerraduras estándar.",
                "Arrow": "Proyectil con punta de hierro. Requiere un arco para ser útil.",
                "Bomb": "Cuidado con la mecha. Explota tras unos pocos segundos.",
                "Grass": "Hierba común. Útil para hacer mezclas o encender hogueras.",
            }
            desc_text = item_descriptions.get(hovered_item_name, "Un objeto misterioso recogido durante tu viaje por Sakuramori.")

            # A) Icono Centrado Arriba
            big_w = hovered_item_img.get_width() * 2
            big_h = hovered_item_img.get_height() * 2
            big_img = pygame.transform.scale(hovered_item_img, (big_w, big_h))
            
            icon_x = desc_rect.x + (desc_rect.w - big_w) // 2
            icon_y = desc_rect.y + (8 * SCALE)
            
            pygame.draw.rect(self.screen, (0, 0, 0), (icon_x-SCALE, icon_y-SCALE, big_w+2*SCALE, big_h+2*SCALE))
            self.screen.blit(big_img, (icon_x, icon_y))

            # B) Nombre Centrado debajo del icono
            name_surf = self.name_font.render(hovered_item_name, True, (255, 215, 0)) 
            name_x = desc_rect.x + (desc_rect.w - name_surf.get_width()) // 2
            name_y = icon_y + big_h + (6 * SCALE)
            self.screen.blit(name_surf, (name_x, name_y))

            # C) Descripción debajo del nombre
            start_desc_y = name_y + name_surf.get_height() + (6 * SCALE)
            max_desc_w = desc_rect.w - (12 * SCALE)
            
            wrapped_desc = self.wrap_text(desc_text, max_desc_w)
            for i, line in enumerate(wrapped_desc):
                line_surf = self.dialogue_font.render(line, True, (180, 180, 180)) 
                self.screen.blit(line_surf, (desc_rect.x + (6 * SCALE), start_desc_y + (i * (8 * SCALE))))

        else:
            info_surf = self.dialogue_font.render("Inspeccionar...", True, (100, 100, 100))
            self.screen.blit(info_surf, (desc_rect.x + (desc_rect.w - info_surf.get_width()) // 2, desc_rect.y + (desc_rect.h - info_surf.get_height()) // 2))

    def load_map(self, filename='map_data.json'):
        self.player_start_state = None
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                data = json.load(f)
                if isinstance(data, dict) and "rooms" in data:
                    self.player_start_state = data.get("player_state", None)
                    return data["rooms"]
                if "0,0" in data: return data
                new_format = {"0,0": {}}
                if isinstance(data, list): new_format["0,0"]['floor'] = data
                else: new_format["0,0"] = data
                return new_format
        return {}

    def save_map(self):
        if self.game_state != 'PLAYING': return
        save_data = {
            "rooms": self.rooms,
            "player_state": {
                "room_x": self.room_x,
                "room_y": self.room_y,
                "x": self.player.rect.centerx,
                "y": self.player.rect.centery,
                "hp": self.player.current_hp_quarters,
                "inventory": self.player.inventory,
                "events": self.game_events,
                "npc_progress": self.npc_progress
            }
        }
        
        os.makedirs('Saves', exist_ok=True)
        
        with open(f'Saves/save_slot_{self.current_slot}.json', 'w') as f:
            json.dump(save_data, f) 

        if self.edit_mode:
            with open('map_data.json', 'w') as f:
                json.dump(save_data, f)
        print(f"¡Partida guardada en la Ranura {self.current_slot}!")

    def load_dialogues(self, filename='dialogues.json'):
        if os.path.exists(filename):
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print(f"Error: El archivo {filename} tiene un error de formato JSON.")
        
        print(f"Advertencia: No se pudo cargar {filename}. Usando diálogos por defecto.")
        return {
            "default": {
                "default": [["Falta el archivo dialogues.json"]]
            }
        }
    
    def load_npc_names(self, filename='npc_names.json'):
        if os.path.exists(filename):
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print(f"Error: El archivo {filename} tiene un error de formato JSON.")
        return {}
    
    def load_npc_voices(self, filename='npc_voices.json'):
        if os.path.exists(filename):
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print(f"Error: El archivo {filename} tiene un error de formato JSON.")
        return {}
    
    def load_map_events(self, filename='map_events.json'):
        if os.path.exists(filename):
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print(f"Error: El archivo {filename} tiene un error de formato JSON.")
        return {}
    
    def get_faceset(self, name):
        if name in self.faceset_cache:
            return self.faceset_cache[name]
            
        faceset = None
        for folder in ['Character', 'Boss']:
            path = f'{folder}/{name}/Faceset.png'
            if os.path.exists(path):
                try:
                    img = pygame.image.load(path).convert_alpha()
                    faceset = pygame.transform.scale(img, (img.get_width() * SCALE, img.get_height() * SCALE))
                    break
                except pygame.error:
                    pass
                    
        self.faceset_cache[name] = faceset
        return faceset
        
    def get_current_dialogue_info(self):
        if not self.in_dialogue or not self.dialogue_text:
            return "???", "...", None
            
        full_raw_text = self.dialogue_text[self.dialogue_page]
        display_name = self.interacting_npc.name if self.interacting_npc else "???"
        display_text = full_raw_text
        display_faceset = self.interacting_npc.faceset if self.interacting_npc else None

        if ": " in full_raw_text:
            parts = full_raw_text.split(": ", 1)
            if " " not in parts[0]: 
                display_name = parts[0]
                display_text = parts[1]
                display_faceset = self.get_faceset(display_name)
                
        return display_name, display_text, display_faceset

    def trigger_event(self, event_name):
        # Si el evento ya estaba activado, no hacemos nada
        if self.game_events.get(event_name): 
            return
            
        self.game_events[event_name] = True
        print(f"Evento Global Activado: {event_name}")
        
        if event_name in self.map_events:
            changes = self.map_events[event_name]
            refresh_current_room = False
            
            for change in changes:
                rx, ry = map(int, change['room'].split(','))
                room = self.get_room(rx, ry)
                x, y = change['x'], change['y']
                
                # --- ACCIÓN RÁPIDA: Convertir un bloque en suelo pisable (Escaleras/Cajas) ---
                if change.get('action') == 'block_to_under':
                    tile_id = room['block'][y][x]
                    if tile_id != -1:
                        room['block'][y][x] = -1           # Borramos el objeto físico
                        room['element'][y][x] = tile_id    # Ponemos su dibujo en la capa 'element'
                        room['collision'][y][x] = 0        # Quitamos la colisión
                        room['under'][y][x] = 1            # Hacemos que se dibuje por debajo
                
                else:
                    if 'layer' in change and 'new_tile' in change:
                        room[change['layer']][y][x] = change['new_tile']
                        
                    if 'collision' in change:
                        room['collision'][y][x] = change['collision']
                        
                    if 'under' in change:
                        room['under'][y][x] = change['under']
                        
                    if 'over' in change:
                        room['over'][y][x] = change['over']
                        
                if rx == self.room_x and ry == self.room_y:
                    refresh_current_room = True
                    
            if refresh_current_room:
                self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)
                self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
                self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
                self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
                self.items = self.get_items_for_room(self.room_x, self.room_y)
                self.chests = self.get_chests_for_room(self.room_x, self.room_y)

    def start_game(self, slot, is_new=False):
        self.current_slot = slot
        filename = f'Saves/save_slot_{slot}.json'
        
        # Si es partida nueva, cargamos la plantilla base del mundo
        if is_new or not os.path.exists(filename):
            self.rooms = self.load_map('map_data.json')
            self.player_start_state = None
            self.room_x, self.room_y = -1, 0
        else:
            self.rooms = self.load_map(filename)
            
        if hasattr(self, 'player_start_state') and self.player_start_state:
            self.room_x = self.player_start_state.get("room_x", 0)
            self.room_y = self.player_start_state.get("room_y", 0)
        else:
            self.room_x, self.room_y = -1, 0
            
        self.player.map_data = self.get_room(self.room_x, self.room_y)
        if self.player_start_state:
            self.player.rect.centerx = self.player_start_state.get("x", MAP_PIXEL_WIDTH // 2)
            self.player.rect.centery = self.player_start_state.get("y", MAP_PIXEL_HEIGHT // 2)
            self.player.current_hp_quarters = self.player_start_state.get("hp", self.player.max_hp_quarters)
            self.player.inventory = self.player_start_state.get("inventory", {})
            self.game_events = self.player_start_state.get("events", {'boss1_dead': False})
            self.npc_progress = self.player_start_state.get("npc_progress", {})
        else:
            self.player.rect.centerx = MAP_PIXEL_WIDTH // 2
            self.player.rect.centery = MAP_PIXEL_HEIGHT // 2
            self.player.current_hp_quarters = self.player.max_hp_quarters
            self.player.inventory = {}
            self.game_events = {'boss1_dead': False}
            self.npc_progress = {}
            
        self.checkpoint = {'rx': self.room_x, 'ry': self.room_y, 'x': self.player.rect.centerx, 'y': self.player.rect.centery}
        
        # Limpiamos y recargamos todas las entidades
        self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
        self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
        self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
        self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
        self.items = self.get_items_for_room(self.room_x, self.room_y)
        self.chests = self.get_chests_for_room(self.room_x, self.room_y)
        self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)
        self.setup_particles()
        
        self.old_npcs.empty()
        self.old_animals.empty()
        self.old_monsters.empty()
        self.old_bosses.empty()
        self.old_items.empty()
        self.old_blocks.empty()
        self.old_chests.empty()
        self.old_particles_group.empty()
        
        self.transitioning = False
        self.show_inventory = False
        self.show_map = False
        self.in_dialogue = False

        # --- PREPARAR SALA PARA LA CINEMÁTICA SI ES NUEVA PARTIDA ---
        if is_new:
            room_key = f"{self.room_x},{self.room_y}"
            if room_key not in self.rooms:
                self.rooms[room_key] = self.get_room(self.room_x, self.room_y)
            self.rooms[room_key]['particle'] = 1 
            self.setup_particles()
            
            self.cinematic_timer = 0.0
            
            for p in self.particles_group:
                p.exact_y = random.uniform(-MAP_PIXEL_HEIGHT, -10)
                p.rect.y = int(p.exact_y)

    def get_last_played_slot(self):
        latest_time = 0
        latest_slot = None
        for i in range(1, 5):
            if os.path.exists(f'Saves/save_slot_{i}.json'):
                mtime = os.path.getmtime(f'Saves/save_slot_{i}.json')
                if mtime > latest_time:
                    latest_time = mtime
                    latest_slot = i
        return latest_slot

    def change_state(self, new_state, action=None):
        if self.fade_dir == 0:
            self.next_state = new_state
            self.next_action = action
            self.fade_dir = 1  # Inicia oscurecimiento a negro

    def draw_menus(self, mx, my, mouse_clicked, mouse_pressed):
        # 1. DIBUJAR LA SALA DE FONDO Y OSCURECERLA
        room_data = self.get_room(self.menu_room_x, self.menu_room_y)
        self.draw_room(room_data, 0, 0, draw_player=False, block_group=self.menu_blocks, chest_group=self.menu_chests, particle_group=self.menu_particles)
        
        # Overlay oscuro para que las cajas y el texto destaquen sobre la sala
        overlay = pygame.Surface((MAP_PIXEL_WIDTH, MAP_PIXEL_HEIGHT), pygame.SRCALPHA)
        overlay.fill((8, 8, 10, 150)) 
        self.screen.blit(overlay, (0, 0))
        
        # 2. TÍTULO DEL JUEGO
        title_text = "KEGARE NO KUNI"
        title_shadow = self.title_font.render(title_text, True, (0, 0, 0))
        title_surf = self.title_font.render(title_text, True, (240, 240, 240)) 
        
        tx = (MAP_PIXEL_WIDTH - title_surf.get_width()) // 2
        ty = int(MAP_PIXEL_HEIGHT * 0.08)
        self.screen.blit(title_shadow, (tx + (2 * SCALE), ty + (2 * SCALE))) 
        self.screen.blit(title_surf, (tx, ty))

        # Versión gris muy oscuro
        version_surf = self.dialogue_font.render("v1.0.1", True, (150, 150, 150))
        self.screen.blit(version_surf, (MAP_PIXEL_WIDTH - version_surf.get_width() - (5 * SCALE), MAP_PIXEL_HEIGHT - version_surf.get_height() - (5 * SCALE)))

        # --- MEDIDAS UNIVERSALES PARA TODOS LOS MENÚS ---
        btn_w = 90 * SCALE
        btn_h = 16 * SCALE
        spacing = 20 * SCALE
        
        panel_w = 190 * SCALE
        panel_h = 130 * SCALE # <-- Aumentado para que sea más alta
        panel_x = (MAP_PIXEL_WIDTH - panel_w) // 2
        panel_y = int(MAP_PIXEL_HEIGHT * 0.23)
        
        # Posición inamovible para el botón inferior
        back_x = (MAP_PIXEL_WIDTH - btn_w) // 2
        back_y = panel_y + panel_h - btn_h - (10 * SCALE)

        # --- FUNCIONES AUXILIARES PIXEL-PERFECT ---
        def draw_menu_panel():
            if self.ui_panel_img:
                self.draw_nine_patch(self.screen, self.ui_panel_img, panel_x, panel_y, panel_w, panel_h)
                
                if hasattr(self, 'ui_panel_interior_img') and self.ui_panel_interior_img:
                    margin = 8 * SCALE 
                    inner_x = panel_x + margin
                    inner_y = panel_y + margin
                    inner_w = panel_w - (margin * 2)
                    inner_h = panel_h - (margin * 2)
                    self.draw_nine_patch(self.screen, self.ui_panel_interior_img, inner_x, inner_y, inner_w, inner_h)
            else:
                pygame.draw.rect(self.screen, (10, 10, 12), (panel_x, panel_y, panel_w, panel_h))
                pygame.draw.rect(self.screen, (45, 45, 50), (panel_x, panel_y, panel_w, panel_h), SCALE)

        def draw_pixel_btn(x, y, w, h, text, is_hover, is_danger=False):
            rect = pygame.Rect(x, y, w, h)
            is_pressing = is_hover and mouse_pressed[0]
            
            # 1. Selección de estado y colores
            if is_pressing:
                state = 'pressed'
                text_color = (0, 0, 0)
                txt_y_offset = 1 * SCALE 
            elif is_hover:
                state = 'hover'
                text_color = (0, 0, 0)
                txt_y_offset = 0
            else:
                state = 'normal'
                text_color = (40, 40, 40)
                txt_y_offset = 0
                
            img = self.btn_images.get(state)
            
            # 2. Dibujado de 9-patch robusto
            if img:
                # Calculamos el tamaño de los bordes una vez basándonos en la imagen 'normal'
                # para que todos los estados tengan el mismo marco
                ref_img = self.btn_images.get('normal', img)
                cw = ref_img.get_width() // 3
                ch = ref_img.get_height() // 3
                
                # Dibujamos las esquinas
                self.screen.blit(img, (x, y), (0, 0, cw, ch)) # Top-Left
                self.screen.blit(img, (x + w - cw, y), (img.get_width() - cw, 0, cw, ch)) # Top-Right
                self.screen.blit(img, (x, y + h - ch), (0, img.get_height() - ch, cw, ch)) # Bot-Left
                self.screen.blit(img, (x + w - cw, y + h - ch), (img.get_width() - cw, img.get_height() - ch, cw, ch)) # Bot-Right
                
                # Bordes laterales
                mid_h = h - ch * 2
                self.screen.blit(pygame.transform.scale(img.subsurface(0, ch, cw, ch), (cw, mid_h)), (x, y + ch)) # Left
                self.screen.blit(pygame.transform.scale(img.subsurface(img.get_width() - cw, ch, cw, ch), (cw, mid_h)), (x + w - cw, y + ch)) # Right
                
                # Bordes superior e inferior
                mid_w = w - cw * 2
                self.screen.blit(pygame.transform.scale(img.subsurface(cw, 0, cw, ch), (mid_w, ch)), (x + cw, y)) # Top
                self.screen.blit(pygame.transform.scale(img.subsurface(cw, img.get_height() - ch, cw, ch), (mid_w, ch)), (x + cw, y + h - ch)) # Bottom
                
                # Centro
                self.screen.blit(pygame.transform.scale(img.subsurface(cw, ch, cw, ch), (mid_w, mid_h)), (x + cw, y + ch))
            else:
                # Fallback visual
                pygame.draw.rect(self.screen, (30, 30, 30), rect)
                pygame.draw.rect(self.screen, (200, 200, 200), rect, SCALE)
            
            # 3. Dibujar el texto
            txt_surf = self.name_font.render(text, True, text_color)
            self.screen.blit(txt_surf, (x + (w - txt_surf.get_width()) // 2, y + (h - txt_surf.get_height()) // 2 + txt_y_offset))
            return rect
        
        # ---------------- MENÚ PRINCIPAL ----------------
        if self.game_state == 'MAIN_MENU':
            draw_menu_panel()
            
            buttons = [("Iniciar Viaje", 0), ("Opciones", 1), ("Extras", 2)]
            for text, idx in buttons:
                y = panel_y + (12 * SCALE) + (idx * spacing) 
                is_hover = pygame.Rect(back_x, y, btn_w, btn_h).collidepoint(mx, my)
                draw_pixel_btn(back_x, y, btn_w, btn_h, text, is_hover)
                
                if is_hover and mouse_clicked and self.fade_dir == 0:
                    if text == "Iniciar Viaje": self.change_state('SLOT_MENU')
                    elif text == "Opciones": self.change_state('OPTIONS_MENU')
                    elif text == "Extras": self.change_state('EXTRAS_MENU')
            
            is_danger_hover = pygame.Rect(back_x, back_y, btn_w, btn_h).collidepoint(mx, my)
            draw_pixel_btn(back_x, back_y, btn_w, btn_h, "Abandonar", is_danger_hover, is_danger=True)
            if is_danger_hover and mouse_clicked and self.fade_dir == 0:
                pygame.quit()
                sys.exit()
                        
        # ---------------- MENÚ DE RANURAS ----------------
        elif self.game_state == 'SLOT_MENU':
            draw_menu_panel()

            # --- SUBTÍTULO NEGRO ---
            sub_surf = self.name_font.render("- Crónicas Guardadas -", True, (0, 0, 0))
            self.screen.blit(sub_surf, (panel_x + (panel_w - sub_surf.get_width()) // 2, panel_y + (11 * SCALE)))
            
            slot_w = panel_w - (30 * SCALE)
            slot_start_x = panel_x + (15 * SCALE)
            
            for i in range(1, 5):
                y = panel_y + (24 * SCALE) + ((i-1) * (18 * SCALE))
                exists = os.path.exists(f'Saves/save_slot_{i}.json')
                
                main_w = slot_w - (20 * SCALE) if exists else slot_w
                is_hover = pygame.Rect(slot_start_x, y, main_w, btn_h).collidepoint(mx, my)
                
                status = f"Ranura {i}: Continuar" if exists else f"Ranura {i}: Vacía"
                draw_pixel_btn(slot_start_x, y, main_w, btn_h, status, is_hover)
                
                if is_hover and mouse_clicked and self.fade_dir == 0:
                    if exists: self.change_state('PLAYING', lambda s=i: self.start_game(s, False))
                    else: self.change_state('CINEMATIC', lambda s=i: self.start_game(s, True))
                
                if exists:
                    del_x = slot_start_x + main_w + (4 * SCALE)
                    del_w = 16 * SCALE
                    del_hover = pygame.Rect(del_x, y, del_w, btn_h).collidepoint(mx, my)
                    
                    draw_pixel_btn(del_x, y, del_w, btn_h, " X", del_hover, is_danger=True)
                    if del_hover and mouse_clicked and self.fade_dir == 0:
                        self.slot_to_delete = i
                        self.game_state = 'CONFIRM_DELETE'

            back_hover = pygame.Rect(back_x, back_y, btn_w, btn_h).collidepoint(mx, my)
            draw_pixel_btn(back_x, back_y, btn_w, btn_h, "Volver", back_hover)
            if back_hover and mouse_clicked and self.fade_dir == 0:
                self.change_state('MAIN_MENU')

        # ---------------- CONFIRMACIÓN BORRAR ----------------
        elif self.game_state == 'CONFIRM_DELETE':
            draw_menu_panel()

            # --- TEXTO NEGRO ---
            warn_surf = self.name_font.render(f"¿Borrar la Ranura {self.slot_to_delete}?", True, (0, 0, 0))
            self.screen.blit(warn_surf, (panel_x + (panel_w - warn_surf.get_width()) // 2, panel_y + (40 * SCALE)))
            
            btn_w_half = (120 * SCALE) // 2
            
            si_x = panel_x + (panel_w // 2) - btn_w_half - (4 * SCALE)
            si_hover = pygame.Rect(si_x, back_y, btn_w_half, btn_h).collidepoint(mx, my)
            draw_pixel_btn(si_x, back_y, btn_w_half, btn_h, "Borrar", si_hover, is_danger=True)
            
            no_x = panel_x + (panel_w // 2) + (4 * SCALE)
            no_hover = pygame.Rect(no_x, back_y, btn_w_half, btn_h).collidepoint(mx, my)
            draw_pixel_btn(no_x, back_y, btn_w_half, btn_h, "Volver", no_hover)
            
            if mouse_clicked and self.fade_dir == 0:
                if si_hover:
                    try: os.remove(f'Saves/save_slot_{self.slot_to_delete}.json')
                    except FileNotFoundError: pass
                    self.game_state = 'SLOT_MENU'
                elif no_hover:
                    self.game_state = 'SLOT_MENU'

        # ---------------- MENÚ EXTRAS ----------------
        elif self.game_state == 'EXTRAS_MENU':
            draw_menu_panel()
            
            # --- SUBTÍTULO NEGRO ---
            opt_surf = self.name_font.render("- Extras -", True, (0, 0, 0))
            self.screen.blit(opt_surf, (panel_x + (panel_w - opt_surf.get_width()) // 2, panel_y + (11 * SCALE)))
            
            y_cred = panel_y + (24 * SCALE)
            is_hover = pygame.Rect(back_x, y_cred, btn_w, btn_h).collidepoint(mx, my)
            draw_pixel_btn(back_x, y_cred, btn_w, btn_h, "Créditos", is_hover)
            
            if is_hover and mouse_clicked and self.fade_dir == 0:
                self.credits_y = MAP_PIXEL_HEIGHT
                self.change_state('CREDITS')
                    
            back_hover = pygame.Rect(back_x, back_y, btn_w, btn_h).collidepoint(mx, my)
            draw_pixel_btn(back_x, back_y, btn_w, btn_h, "Volver", back_hover)
            if back_hover and mouse_clicked and self.fade_dir == 0:
                self.change_state('MAIN_MENU')

        # ---------------- MENÚ DE OPCIONES ----------------
        elif self.game_state == 'OPTIONS_MENU':
            draw_menu_panel()

            # --- SUBTÍTULO NEGRO ---
            opt_surf = self.name_font.render("- Ajustes -", True, (0, 0, 0))
            self.screen.blit(opt_surf, (panel_x + (panel_w - opt_surf.get_width()) // 2, panel_y + (11 * SCALE)))

            sliders = [
                ("Música", self.music_vol, 'music'),
                ("Entorno", self.sfx_vol, 'sfx'),
                ("Voces", self.npc_vol, 'npc')
            ]

            slider_w = 90 * SCALE
            slider_h = 4 * SCALE
            slider_x = panel_x + (65 * SCALE)

            for i, (label, vol, slider_id) in enumerate(sliders):
                y = panel_y + (30 * SCALE) + (i * (20 * SCALE))

                # --- ETIQUETAS Y PORCENTAJES EN NEGRO ---
                lbl_surf = self.name_font.render(label, True, (0, 0, 0))
                self.screen.blit(lbl_surf, (slider_x - lbl_surf.get_width() - (10 * SCALE), y - (2 * SCALE)))
                pct_surf = self.dialogue_font.render(f"{int(vol * 100)}%", True, (0, 0, 0))
                self.screen.blit(pct_surf, (slider_x + slider_w + (8 * SCALE), y - (2 * SCALE)))

                pygame.draw.rect(self.screen, (60, 40, 30), (slider_x, y, slider_w, slider_h)) 
                pygame.draw.rect(self.screen, (100, 60, 40), (slider_x, y, slider_w, slider_h), SCALE)
                
                fill_w = int(vol * slider_w)
                if fill_w > 0:
                    pygame.draw.rect(self.screen, (20, 20, 20), (slider_x, y, fill_w, slider_h))

                thumb_w = 4 * SCALE
                thumb_h = 10 * SCALE
                thumb_x = slider_x + fill_w - (thumb_w // 2)
                thumb_y = y - (3 * SCALE)
                
                thumb_rect = pygame.Rect(thumb_x, thumb_y, thumb_w, thumb_h)
                pygame.draw.rect(self.screen, (100, 70, 50), thumb_rect)
                pygame.draw.rect(self.screen, (0, 0, 0), thumb_rect, SCALE)

                mouse_rect = pygame.Rect(slider_x - (5*SCALE), thumb_y - (2*SCALE), slider_w + (10*SCALE), thumb_h + (4*SCALE))
                if mouse_pressed[0]:
                    if mouse_rect.collidepoint(mx, my) and self.dragging_slider is None:
                        self.dragging_slider = slider_id
                    
                    if self.dragging_slider == slider_id:
                        new_vol = max(0.0, min(1.0, (mx - slider_x) / slider_w))
                        if slider_id == 'music':
                            self.music_vol = new_vol
                            pygame.mixer.music.set_volume(self.music_vol)
                        elif slider_id == 'sfx':
                            self.sfx_vol = new_vol
                            self.update_sfx_volumes()
                        elif slider_id == 'npc':
                            self.npc_vol = new_vol
                            self.update_sfx_volumes()
                else:
                    if self.dragging_slider == slider_id: 
                        self.dragging_slider = None

            back_hover = pygame.Rect(back_x, back_y, btn_w, btn_h).collidepoint(mx, my)
            draw_pixel_btn(back_x, back_y, btn_w, btn_h, "Guardar", back_hover)
            
            if back_hover and mouse_clicked and self.fade_dir == 0:
                self.save_settings() 
                self.change_state('MAIN_MENU')

    def get_room(self, rx, ry):
        key = f"{rx},{ry}"
        if key not in self.rooms:
            self.rooms[key] = {layer: [[-1 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)] for layer in self.layer_names}
            self.rooms[key]['collision'] = [[0 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
            self.rooms[key]['over'] = [[0 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)] 
            self.rooms[key]['doors'] = {} 
            self.rooms[key]['boss'] = [[-1 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
        else:
            for layer in self.layer_names:
                if layer not in self.rooms[key]:
                    self.rooms[key][layer] = [[-1 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
                    
            if 'collision' not in self.rooms[key]:
                self.rooms[key]['collision'] = [[0 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
            if 'over' not in self.rooms[key]:
                self.rooms[key]['over'] = [[0 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
            if 'under' not in self.rooms[key]:
                self.rooms[key]['under'] = [[0 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
            if 'doors' not in self.rooms[key]:
                self.rooms[key]['doors'] = {}
            if 'particle' not in self.rooms[key]:
                self.rooms[key]['particle'] = 0  # 0: Ninguna, 1: Pink, 2: Green
            if 'music' not in self.rooms[key]:
                self.rooms[key]['music'] = 0
            if 'boss' not in self.rooms[key]:
                self.rooms[key]['boss'] = [[-1 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
            if 'chest_data' not in self.rooms[key]:
                self.rooms[key]['chest_data'] = {}

        return self.rooms[key]

    def draw_world_map(self):
        # 1. Fondo oscuro translúcido (Estilo limpio/UI Moderna)
        overlay = pygame.Surface((MAP_PIXEL_WIDTH, MAP_PIXEL_HEIGHT), pygame.SRCALPHA)
        overlay.fill((15, 15, 18, 230))
        self.screen.blit(overlay, (0, 0))
        
        if not self.rooms: return
        
        # 2. Recopilar las coordenadas de las salas válidas
        room_coords = []
        for key in self.rooms.keys():
            try:
                rx, ry = map(int, key.split(','))
                room = self.rooms[key]
                has_data = False
                for row in room.get('floor', []):
                    if any(t != -1 for t in row):
                        has_data = True
                        break
                if has_data or (rx == self.room_x and ry == self.room_y):
                    room_coords.append((rx, ry))
            except ValueError:
                continue 
                
        if not room_coords: return
        
        min_rx = min(c[0] for c in room_coords)
        max_rx = max(c[0] for c in room_coords)
        min_ry = min(c[1] for c in room_coords)
        max_ry = max(c[1] for c in room_coords)
        
        # 3. Calcular escala geométrica y centrado (Las salas se reducen a un ~10%)
        scale_factor = 0.10
        mini_w = int(MAP_PIXEL_WIDTH * scale_factor)
        mini_h = int(MAP_PIXEL_HEIGHT * scale_factor)
        padding = 10 # Margen entre salas
        offset_x = (MAP_PIXEL_WIDTH // 2) - (self.room_x - min_rx) * (mini_w + padding) - (mini_w // 2)
        offset_y = (MAP_PIXEL_HEIGHT // 2) - (self.room_y - min_ry) * (mini_h + padding) - (mini_h // 2)
        
        # Título superior
        title = self.font.render("MAPA DEL MUNDO", True, (255, 255, 255))
        self.screen.blit(title, ((MAP_PIXEL_WIDTH - title.get_width()) // 2, 40))
        
        # 4. Renderizar las salas
        for rx, ry in room_coords:
            room = self.rooms[f"{rx},{ry}"]
            x = offset_x + (rx - min_rx) * (mini_w + padding)
            y = offset_y + (ry - min_ry) * (mini_h + padding)
            
            rect = pygame.Rect(x, y, mini_w, mini_h)
            is_current = (rx == self.room_x and ry == self.room_y)

            bg_color = (45, 90, 60) if is_current else (35, 35, 40)
            border_color = (180, 255, 180) if is_current else (80, 80, 90)
            obs_color = (70, 130, 85) if is_current else (55, 55, 60) # Color para los obstáculos
            
            # Base de la sala
            pygame.draw.rect(self.screen, bg_color, rect, border_radius=4)
            
            if 'collision' in room:
                tile_w = max(1, int(mini_w / MAP_WIDTH)) + 1
                tile_h = max(1, int(mini_h / MAP_HEIGHT)) + 1
                for row in range(MAP_HEIGHT):
                    for col in range(MAP_WIDTH):
                        if room['collision'][row][col] == 1:
                            tile_x = x + int((col / MAP_WIDTH) * mini_w)
                            tile_y = y + int((row / MAP_HEIGHT) * mini_h)
                            # Se dibujan pequeños bloques usando la matriz de colisiones
                            pygame.draw.rect(self.screen, obs_color, (tile_x, tile_y, tile_w, tile_h))
            
            # Puntos azules marcando las puertas/conexiones
            if 'doors' in room:
                for door_str in room['doors']:
                    d_col, d_row = map(int, door_str.split(','))
                    dx = x + int((d_col / MAP_WIDTH) * mini_w)
                    dy = y + int((d_row / MAP_HEIGHT) * mini_h)
                    pygame.draw.circle(self.screen, (100, 200, 255), (dx, dy), 2)
                    
            # Borde
            pygame.draw.rect(self.screen, border_color, rect, 2, border_radius=4)
            
            # Posición exacta del jugador (punto rojo con animación de latido)
            if is_current:
                px = x + int((self.player.rect.centerx / MAP_PIXEL_WIDTH) * mini_w)
                py = y + int((self.player.rect.centery / MAP_PIXEL_HEIGHT) * mini_h)
                
                pulse = abs(math.sin(pygame.time.get_ticks() / 250.0))
                pygame.draw.circle(self.screen, (255, 50, 50), (px, py), 3 + int(pulse * 2))
                pygame.draw.circle(self.screen, (255, 255, 255), (px, py), 1 + int(pulse * 2))

    def get_entities_for_room(self, rx, ry, layer_name, folder, entity_list):
        group = pygame.sprite.Group()
        current_room = self.get_room(rx, ry)
        grid_size = TILE_SIZE * SCALE
        
        for row in range(MAP_HEIGHT):
            for col in range(MAP_WIDTH):
                ent_id = current_room[layer_name][row][col]
                if ent_id != -1 and ent_id < len(entity_list): 
                    name = entity_list[ent_id]
                    sheet_path = f'{folder}/{name}/SpriteSheet.png'
                    x = col * grid_size
                    y = row * grid_size
                    group.add(Entity(sheet_path, x, y, name=name, map_data=current_room, entity_type=layer_name))
        return group
    
    def get_bosses_for_room(self, rx, ry):
        group = pygame.sprite.Group()
        current_room = self.get_room(rx, ry)
        grid_size = TILE_SIZE * SCALE
        
        for row in range(MAP_HEIGHT):
            for col in range(MAP_WIDTH):
                ent_id = current_room.get('boss', [[-1]*MAP_WIDTH]*MAP_HEIGHT)[row][col]
                if ent_id != -1 and ent_id < len(BOSS_LIST): 
                    name = BOSS_LIST[ent_id]
                    x = col * grid_size
                    y = row * grid_size
                    group.add(BossEntity(x, y, name, current_room, col, row))
        return group

    def get_items_for_room(self, rx, ry):
        group = pygame.sprite.Group()
        current_room = self.get_room(rx, ry)
        grid_size = TILE_SIZE * SCALE
        
        for row in range(MAP_HEIGHT):
            for col in range(MAP_WIDTH):
                item_id = current_room['item'][row][col]
                if item_id != -1 and item_id < len(ALL_ITEMS): 
                    folder, name = ALL_ITEMS[item_id]
                    frames = self.tilesets['item'].item_frames[item_id]
                    x = col * grid_size
                    y = row * grid_size
                    group.add(ItemEntity(frames, x, y, name, current_room, col, row))
        return group
    
    def get_chests_for_room(self, rx, ry):
        group = pygame.sprite.Group()
        current_room = self.get_room(rx, ry)
        grid_size = TILE_SIZE * SCALE
        
        for row in range(MAP_HEIGHT):
            for col in range(MAP_WIDTH):
                chest_id = current_room.get('chest', [[-1]*MAP_WIDTH]*MAP_HEIGHT)[row][col]
                if chest_id != -1:
                    x = col * grid_size
                    y = row * grid_size
                    group.add(ChestEntity(x, y, chest_id, col, row, current_room))
        return group

    def get_blocks_for_room(self, rx, ry):
        group = pygame.sprite.Group()
        current_room = self.get_room(rx, ry)
        grid_size = TILE_SIZE * SCALE
        
        for row in range(MAP_HEIGHT):
            for col in range(MAP_WIDTH):
                block_id = current_room['block'][row][col]
                if block_id != -1 and block_id < len(self.tilesets['block'].tiles):
                    image = self.tilesets['block'].tiles[block_id]
                    x = col * grid_size
                    y = row * grid_size
                    group.add(BlockEntity(image, x, y, col, row, current_room))
        return group

    def start_transition(self, direction):
        self.transitioning = True
        self.trans_dir = direction
        self.trans_progress = 0.0
        
        self.old_room_x = self.room_x
        self.old_room_y = self.room_y
        
        self.old_npcs = self.npcs
        self.old_animals = self.animals
        self.old_monsters = self.monsters
        self.old_bosses = self.bosses
        self.old_items = self.items 
        self.old_blocks = self.blocks
        self.old_chests = self.chests
        self.old_particles_group = self.particles_group.copy()
        
        self.player.attacking = False
        self.player.weapon_image = None
        self.player.pushing = False
        
        if direction == 'right': 
            self.room_x += 1
            self.player.rect.x -= MAP_PIXEL_WIDTH
        elif direction == 'left': 
            self.room_x -= 1
            self.player.rect.x += MAP_PIXEL_WIDTH
        elif direction == 'up': 
            self.room_y -= 1
            self.player.rect.y += MAP_PIXEL_HEIGHT
        elif direction == 'down': 
            self.room_y += 1
            self.player.rect.y -= MAP_PIXEL_HEIGHT
            
        self.get_room(self.room_x, self.room_y)
        self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
        self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
        self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
        self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
        self.items = self.get_items_for_room(self.room_x, self.room_y)
        self.chests = self.get_chests_for_room(self.room_x, self.room_y)
        self.blocks = self.get_blocks_for_room(self.room_x, self.room_y) # AÑADIDO
        self.setup_particles()

    def toggle_edit_mode(self):
        self.edit_mode = not self.edit_mode
        self.door_mode = 0 
        if self.edit_mode:
            self.screen = pygame.display.set_mode((MAP_PIXEL_WIDTH + UI_WIDTH, MAP_PIXEL_HEIGHT))
        else:
            self.screen = pygame.display.set_mode((MAP_PIXEL_WIDTH, MAP_PIXEL_HEIGHT))

    def draw_room(self, room_data, offset_x, offset_y, draw_player=False, npc_group=None, monster_group=None, item_group=None, block_group=None, particle_group=None, boss_group=None, chest_group=None):
        grid_size = TILE_SIZE * SCALE
        
        base_layers = ['water', 'floor', 'floor_detail', 'interior_floor', 'field', 'desert', 'relief_base']
        for layer in base_layers:
            for row in range(MAP_HEIGHT):
                for col in range(MAP_WIDTH):
                    tile_id = room_data[layer][row][col]
                    if tile_id != -1 and tile_id < len(self.tilesets[layer].tiles):
                        x = col * grid_size + offset_x
                        y = row * grid_size + offset_y
                        self.screen.blit(self.tilesets[layer].tiles[tile_id], (x, y))

        y_sort_group = []
        top_layers = ['nature', 'village', 'house', 'interior', 'bed', 'camp', 'dungeon', 'element', 'relief', 'tower']
        for layer_index, layer in enumerate(top_layers):
            for row in range(MAP_HEIGHT):
                for col in range(MAP_WIDTH):
                    tile_id = room_data[layer][row][col]
                    if tile_id != -1 and tile_id < len(self.tilesets[layer].tiles):
                        x = col * grid_size + offset_x
                        y = row * grid_size + offset_y
                        
                        if room_data.get('under', [[0]*MAP_WIDTH]*MAP_HEIGHT)[row][col] == 1:
                            y_depth = -float('inf')
                        elif room_data['over'][row][col] == 1:
                            y_depth = float('inf')
                        else:
                            y_depth = y + grid_size
                            
                        y_sort_group.append({
                            'image': self.tilesets[layer].tiles[tile_id],
                            'x': x,
                            'y': y,
                            'depth': y_depth,
                            'z_index': layer_index 
                        })

        if item_group:
            for item in item_group:
                item_depth = item.rect.centery + offset_y
                y_sort_group.append({
                    'image': item.image,
                    'x': item.rect.x + offset_x,
                    'y': item.rect.y + offset_y,
                    'depth': item_depth,
                    'z_index': 8 
                })

        if chest_group:
            for chest in chest_group:
                chest_depth = chest.rect.centery + offset_y
                y_sort_group.append({
                    'image': chest.image,
                    'x': chest.rect.x + offset_x,
                    'y': chest.rect.y + offset_y,
                    'depth': chest_depth,
                    'z_index': 8 
                })

        if block_group:
            for block in block_group:
                block_depth = block.rect.centery + offset_y
                y_sort_group.append({
                    'image': block.image,
                    'x': block.rect.x + offset_x,
                    'y': block.rect.y + offset_y,
                    'depth': block_depth,
                    'z_index': 8 
                })

        if draw_player:
            player_depth = self.player.rect.centery + offset_y + 10 + 16 
            
            if self.player.invulnerable_timer <= 0 or self.player.rolling or int(self.player.invulnerable_timer * 10) % 2 == 0:
                if self.shadow_img:
                    sh_x = self.player.rect.centerx + offset_x - (self.shadow_img.get_width() // 2)
                    sh_y = self.player.rect.bottom + offset_y - (self.shadow_img.get_height() // 2) - (10 * SCALE)
                    y_sort_group.append({
                        'image': self.shadow_img,
                        'x': sh_x,
                        'y': sh_y,
                        'depth': player_depth,
                        'z_index': 8 
                    })
                    
                y_sort_group.append({
                    'image': self.player.image,
                    'x': self.player.rect.x + offset_x,
                    'y': self.player.rect.y + offset_y,
                    'depth': player_depth,
                    'z_index': 10 
                })

                if self.player.attacking and self.player.weapon_image:
                    w_z = 9 if self.player.direction == 'up' else 11
                    y_sort_group.append({
                        'image': self.player.weapon_image,
                        'x': self.player.rect.x + offset_x + self.player.weapon_offset[0],
                        'y': self.player.rect.y + offset_y + self.player.weapon_offset[1],
                        'depth': player_depth + 1, 
                        'z_index': w_z
                    })

                if self.player.picking_up and self.player.pickup_item_image:
                    frames = self.player.animations_pickup['down']
                    if self.player.frame_index == len(frames) - 1:
                        item_img = self.player.pickup_item_image
                        item_w = item_img.get_width()
                        item_h = item_img.get_height()
                        
                        item_x = self.player.rect.x + offset_x + (self.player.rect.width - item_w) // 2
                        item_y = self.player.rect.y + offset_y - item_h + (15 * SCALE) 
                        
                        y_sort_group.append({
                            'image': item_img,
                            'x': item_x,
                            'y': item_y,
                            'depth': player_depth + 1, 
                            'z_index': 12 
                        })
            
        if npc_group:
            for npc in npc_group:
                npc_depth = npc.rect.centery + offset_y + 10 + 16 
                
                if self.shadow_img:
                    sh_x = npc.rect.centerx + offset_x - (self.shadow_img.get_width() // 2)
                    # Pasamos de +1 a -1 para subirla 2 píxeles exactos del sprite
                    sh_y = npc.rect.bottom + offset_y - (self.shadow_img.get_height() // 2) - (1 * SCALE)
                    y_sort_group.append({
                        'image': self.shadow_img,
                        'x': sh_x,
                        'y': sh_y,
                        'depth': npc_depth,
                        'z_index': 8 
                    })
                    
                y_sort_group.append({
                    'image': npc.image,
                    'x': npc.rect.x + offset_x,
                    'y': npc.rect.y + offset_y,
                    'depth': npc_depth,
                    'z_index': 9 
                })
                
        if monster_group:
            for monster in monster_group:
                monster_depth = monster.rect.centery + offset_y + 10 + 16 
                
                if self.shadow_img:
                    sh_x = monster.rect.centerx + offset_x - (self.shadow_img.get_width() // 2)
                    sh_y = monster.rect.bottom + offset_y - (self.shadow_img.get_height() // 2) - (2 * SCALE)
                    y_sort_group.append({
                        'image': self.shadow_img,
                        'x': sh_x,
                        'y': sh_y,
                        'depth': monster_depth,
                        'z_index': 8 
                    })
                    
                y_sort_group.append({
                    'image': monster.image,
                    'x': monster.rect.x + offset_x,
                    'y': monster.rect.y + offset_y,
                    'depth': monster_depth,
                    'z_index': 9 
                })

        if boss_group:
            for boss in boss_group:
                boss_depth = boss.rect.bottom + offset_y
                    
                y_sort_group.append({
                    'image': boss.image,
                    'x': boss.rect.x + offset_x,
                    'y': boss.rect.y + offset_y,
                    'depth': boss_depth,
                    'z_index': 9 
                })

        y_sort_group.sort(key=lambda obj: (obj['depth'], obj['z_index']))

        for obj in y_sort_group:
            self.screen.blit(obj['image'], (obj['x'], obj['y']))

        if monster_group:
            for monster in monster_group:
                monster.draw_health_bar(self.screen, offset_x, offset_y, self.enemy_life_bar_img)
                
        if npc_group and self.bubble_frames:
            for npc in npc_group:
                if npc.show_bubble:
                    b_img = self.bubble_frames[npc.bubble_frame]
                    bx = npc.rect.centerx + offset_x - (b_img.get_width() // 2)
                    by = npc.rect.top + offset_y - b_img.get_height() - (5 * SCALE) + int(npc.bubble_y_offset)
                    self.screen.blit(b_img, (bx, by))

        if particle_group:
            for particle in particle_group:
                self.screen.blit(particle.image, (particle.rect.x + offset_x, particle.rect.y + offset_y))

        if self.edit_mode and offset_x == 0 and offset_y == 0:
            for row in range(MAP_HEIGHT):
                for col in range(MAP_WIDTH):
                    x = col * grid_size
                    y = row * grid_size
                    if room_data['collision'][row][col] == 1:
                        self.screen.blit(self.col_surf, (x, y))
                    if room_data['over'][row][col] == 1:
                        self.screen.blit(self.over_surf, (x, y))
                    if room_data.get('under', [[0]*MAP_WIDTH]*MAP_HEIGHT)[row][col] == 1:
                        self.screen.blit(self.under_surf, (x, y))
            
            for door_coords in room_data['doors'].keys():
                d_col, d_row = map(int, door_coords.split(','))
                self.screen.blit(self.door_surf, (d_col * grid_size, d_row * grid_size))
                
            for x in range(0, MAP_PIXEL_WIDTH + 1, grid_size):
                pygame.draw.line(self.screen, (0, 0, 0), (x, 0), (x, MAP_PIXEL_HEIGHT))
            for y in range(0, MAP_PIXEL_HEIGHT + 1, grid_size):
                pygame.draw.line(self.screen, (0, 0, 0), (0, y), (MAP_PIXEL_WIDTH, y))

            if not self.transitioning:
                pygame.draw.rect(self.screen, (0, 255, 0), self.player.get_hitbox(), 2)
                if monster_group:
                    for m in monster_group:
                        pygame.draw.rect(self.screen, (255, 0, 0), m.get_hitbox(), 2)

    def draw_ui(self):
        ui_rect = pygame.Rect(MAP_PIXEL_WIDTH, 0, UI_WIDTH, MAP_PIXEL_HEIGHT)
        pygame.draw.rect(self.screen, (40, 40, 45), ui_rect)
        pygame.draw.line(self.screen, (200, 200, 200), (MAP_PIXEL_WIDTH, 0), (MAP_PIXEL_WIDTH, MAP_PIXEL_HEIGHT), 2)

        color_layer = (150, 255, 150)
        color_col = (255, 100, 100) if self.brush_collision else (150, 150, 150)
        color_over = (100, 200, 255) if self.brush_over else (150, 150, 150)
        color_under = (100, 255, 255) if self.brush_under else (150, 150, 150)
        door_states = ["OFF", "PINTAR ORIGEN", "PINTAR DESTINO"]
        color_door = (255, 100, 255) if self.door_mode > 0 else (150, 150, 150)
        
        surf_layer = self.small_font.render(f"CAPA: {self.active_layer.upper()}", True, color_layer)
        surf_keys = self.small_font.render("(Teclas 1 al 9, y 0 para cambiar)", True, (200, 200, 200))
        surf_col = self.small_font.render(f"Colisión: {'ON' if self.brush_collision else 'OFF'} (C)", True, color_col)
        surf_over = self.small_font.render(f"Modo Over: {'ON' if self.brush_over else 'OFF'} (O)", True, color_over)
        surf_under = self.small_font.render(f"Modo Under: {'ON' if self.brush_under else 'OFF'} (U)", True, color_under)
        surf_door = self.small_font.render(f"Puerta: {door_states[self.door_mode]} (P)", True, color_door)
        surf_room = self.small_font.render(f"ZONA: ({self.room_x}, {self.room_y}) [Flechas]", True, (150, 200, 255))
        
        self.screen.blit(surf_layer, (MAP_PIXEL_WIDTH + 10, 10))
        self.screen.blit(surf_keys, (MAP_PIXEL_WIDTH + 10, 35))
        self.screen.blit(surf_col, (MAP_PIXEL_WIDTH + 10, 60))
        self.screen.blit(surf_over, (MAP_PIXEL_WIDTH + 10, 85))
        self.screen.blit(surf_under, (MAP_PIXEL_WIDTH + 10, 110)) # <-- NUEVO
        self.screen.blit(surf_door, (MAP_PIXEL_WIDTH + 10, 135))  # Bajado 25px
        self.screen.blit(surf_room, (MAP_PIXEL_WIDTH + 10, 160))  # Bajado 25px

        particle_states = ["OFF", "ROSA", "VERDE"]
        curr_p = self.get_room(self.room_x, self.room_y).get('particle', 0)
        surf_particle = self.small_font.render(f"Hojas: {particle_states[curr_p]} (L)", True, (255, 200, 100))
        self.screen.blit(surf_particle, (MAP_PIXEL_WIDTH + 10, 185)) 
        music_states = ["CEREZOS", "CAMINO", "BOSQUE", "BAMBÚ", "CAMPOS", "CIUDAD", "RUINAS"]
        curr_m = self.get_room(self.room_x, self.room_y).get('music', 0)
        surf_music = self.small_font.render(f"Música: {music_states[curr_m]} (N)", True, (200, 150, 255))
        self.screen.blit(surf_music, (MAP_PIXEL_WIDTH + 10, 210))

        cols, margin = 4, 10
        tile_size_ui = TILE_SIZE * SCALE
        
        if self.active_layer == 'chest':
            loot_idx = getattr(self, 'last_selected_item', 0)
            if loot_idx < len(ALL_ITEMS):
                loot_name = ALL_ITEMS[loot_idx][1]
                surf_loot = self.font.render(f"Loot a guardar: {loot_name}", True, (255, 215, 0))
                self.screen.blit(surf_loot, (MAP_PIXEL_WIDTH + 10, 235))

        start_y = 265 - self.ui_scroll

        for i, tile in enumerate(self.tilesets[self.active_layer].tiles):
            x = (MAP_PIXEL_WIDTH + margin) + (i % cols) * (tile_size_ui + margin)
            y = start_y + (i // cols) * (tile_size_ui + margin)
            if y + tile_size_ui > 235 and y < MAP_PIXEL_HEIGHT: 
                self.screen.blit(tile, (x, y))
                if i == self.selected_tile_index and self.door_mode == 0:
                    pygame.draw.rect(self.screen, (255, 255, 0), (x, y, tile_size_ui, tile_size_ui), 3)

    def handle_mouse_clicks(self):
        mx, my = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()
        grid_size = TILE_SIZE * SCALE
        current_room = self.get_room(self.room_x, self.room_y)
        
        if mx >= MAP_PIXEL_WIDTH:
            if mouse_pressed[0] and self.door_mode == 0: 
                rel_x = mx - (MAP_PIXEL_WIDTH + 10)
                rel_y = my - (240 - self.ui_scroll)
                
                if rel_x >= 0 and rel_y >= 0:
                    col, row = rel_x // (grid_size + 10), rel_y // (grid_size + 10)
                    if col < 4: 
                        idx = row * 4 + col
                        if idx < len(self.tilesets[self.active_layer].tiles):
                            self.selected_tile_index = idx
                            if self.active_layer == 'item':
                                self.last_selected_item = idx

        else:
            grid_col, grid_row = mx // grid_size, my // grid_size
            if 0 <= grid_col < MAP_WIDTH and 0 <= grid_row < MAP_HEIGHT:
                if self.door_mode > 0:
                    if mouse_pressed[0]: 
                        if self.door_mode == 1:
                            self.door_origin = (self.room_x, self.room_y, grid_col, grid_row)
                            self.door_mode = 2 
                            pygame.time.delay(200) 
                        elif self.door_mode == 2:
                            dest_rx, dest_ry = self.room_x, self.room_y
                            dest_x = grid_col * grid_size + (grid_size // 2)
                            dest_y = (grid_row - 1) * grid_size + (grid_size // 2)
                            
                            o_rx, o_ry, o_col, o_row = self.door_origin
                            origin_x = o_col * grid_size + (grid_size // 2)
                            origin_y = (o_row + 1) * grid_size + (grid_size // 2)
                            
                            origin_room = self.get_room(o_rx, o_ry)
                            dest_room = self.get_room(dest_rx, dest_ry)
                            
                            origin_room['doors'][f"{o_col},{o_row}"] = {
                                'rx': dest_rx, 'ry': dest_ry, 'x': dest_x, 'y': dest_y
                            }
                            dest_room['doors'][f"{grid_col},{grid_row}"] = {
                                'rx': o_rx, 'ry': o_ry, 'x': origin_x, 'y': origin_y
                            }
                            self.door_mode = 0 
                            print(f"Puerta bidireccional enlazada.")
                            pygame.time.delay(200)
                else:
                    if mouse_pressed[0]: 
                        current_room[self.active_layer][grid_row][grid_col] = self.selected_tile_index
                        current_room['collision'][grid_row][grid_col] = 1 if self.brush_collision else 0
                        current_room['over'][grid_row][grid_col] = 1 if self.brush_over else 0
                        current_room['under'][grid_row][grid_col] = 1 if self.brush_under else 0
                        
                        if self.active_layer == 'npc':
                            self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
                        if self.active_layer == 'animal':
                            self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
                        if self.active_layer == 'monster':
                            self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
                        if self.active_layer == 'boss':
                            self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
                        if self.active_layer == 'item':
                            self.items = self.get_items_for_room(self.room_x, self.room_y)
                        if self.active_layer == 'chest':
                            self.chests = self.get_chests_for_room(self.room_x, self.room_y)
                        if self.active_layer == 'block':
                            self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)
                        if self.active_layer == 'chest':
                            current_room['collision'][grid_row][grid_col] = 1
                            if 'chest_data' not in current_room:
                                current_room['chest_data'] = {}
                            current_room['chest_data'][f"{grid_col},{grid_row}"] = {
                                'opened': False,
                                'loot_id': getattr(self, 'last_selected_item', 0)
                            }
                            self.chests = self.get_chests_for_room(self.room_x, self.room_y)
                            
                    elif mouse_pressed[2]:
                        current_room[self.active_layer][grid_row][grid_col] = -1
                        current_room['collision'][grid_row][grid_col] = 0
                        current_room['over'][grid_row][grid_col] = 0
                        current_room['under'][grid_row][grid_col] = 0
                        current_room['doors'].pop(f"{grid_col},{grid_row}", None)
                        
                        if self.active_layer == 'npc':
                            self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
                        if self.active_layer == 'animal':
                            self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
                        if self.active_layer == 'monster':
                            self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
                        if self.active_layer == 'boss':
                            self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
                        if self.active_layer == 'item':
                            self.items = self.get_items_for_room(self.room_x, self.room_y)
                        if self.active_layer == 'block':
                            self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)
                        if self.active_layer == 'chest':
                            self.chests = self.get_chests_for_room(self.room_x, self.room_y)
                        if self.active_layer == 'chest':
                            if 'chest_data' in current_room:
                                current_room['chest_data'].pop(f"{grid_col},{grid_row}", None)
                            self.chests = self.get_chests_for_room(self.room_x, self.room_y)

    def setup_particles(self):
        self.particles_group.empty()
        room_data = self.get_room(self.room_x, self.room_y)
        p_type = room_data.get('particle', 0)
        
        frames = None
        if p_type == 1:
            frames = self.leaf_frames['Pink']
        elif p_type == 2:
            frames = self.leaf_frames['Green']
            
        if frames:
            for _ in range(15):
                x = random.uniform(-100, MAP_PIXEL_WIDTH + 100)
                y = random.uniform(-50, MAP_PIXEL_HEIGHT)
                self.particles_group.add(LeafParticle(frames, x, y))

    def run(self):
        while True:
            dt = self.clock.tick(FPS) / 1000.0 
            mx, my = pygame.mouse.get_pos()
            mouse_clicked = False
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    if self.game_state == 'PLAYING': self.save_map()
                    pygame.quit()
                    sys.exit()
                    
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mouse_clicked = True
                    
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        if self.game_state == 'PLAYING':
                            if self.edit_mode: self.toggle_edit_mode()
                            else:
                                self.save_map()
                                self.change_state('MAIN_MENU')
                        elif self.game_state == 'CREDITS' and self.fade_dir == 0:
                            self.change_state('EXTRAS_MENU')
                            
                    if self.game_state == 'PLAYING':
                        ctrl_pressed = pygame.key.get_mods() & pygame.KMOD_CTRL
                        if not self.edit_mode and not self.transitioning and self.player.picking_up:
                            frames = self.player.animations_pickup['down']
                            if self.player.frame_index == len(frames) - 1:
                                self.player.end_pickup()
                                continue 

                        if event.key == pygame.K_F5:
                            self.toggle_edit_mode()
                        if event.key == pygame.K_g:
                            self.save_map()
                        
                        if event.key == pygame.K_c and self.edit_mode:
                            if ctrl_pressed:
                                self.clipboard_room = copy.deepcopy(self.get_room(self.room_x, self.room_y))
                                print("¡Sala copiada!")
                            else:
                                self.brush_collision = not self.brush_collision

                        if event.key == pygame.K_x and self.edit_mode and ctrl_pressed:
                            self.clipboard_room = copy.deepcopy(self.get_room(self.room_x, self.room_y))
                            room_key = f"{self.room_x},{self.room_y}"
                            self.rooms[room_key] = {layer: [[-1 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)] for layer in self.layer_names}
                            self.rooms[room_key]['collision'] = [[0 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
                            self.rooms[room_key]['over'] = [[0 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
                            self.rooms[room_key]['under'] = [[0 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
                            self.rooms[room_key]['doors'] = {}
                            self.rooms[room_key]['particle'] = 0
                            
                            self.npcs.empty()
                            self.animals.empty()
                            self.monsters.empty()
                            self.bosses.empty()
                            self.items.empty()
                            self.blocks.empty()
                            self.particles_group.empty()
                            print("¡Sala cortada (limpiada)!")

                        if event.key == pygame.K_v and self.edit_mode and ctrl_pressed:
                            if self.clipboard_room:
                                room_key = f"{self.room_x},{self.room_y}"
                                self.rooms[room_key] = copy.deepcopy(self.clipboard_room)
                                self.rooms[room_key]['doors'] = {}
                                
                                self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
                                self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
                                self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
                                self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
                                self.items = self.get_items_for_room(self.room_x, self.room_y)
                                self.chests = self.get_chests_for_room(self.room_x, self.room_y)
                                self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)
                                self.setup_particles()
                                print("¡Sala pegada!")

                        if event.key == pygame.K_o and self.edit_mode:
                            self.brush_over = not self.brush_over
                        if event.key == pygame.K_u and self.edit_mode:
                            self.brush_under = not self.brush_under
                        if event.key == pygame.K_p and self.edit_mode:
                            self.door_mode = 1 if self.door_mode == 0 else 0
                            
                        if event.key == pygame.K_h and not self.edit_mode:
                            self.player.take_damage(1)

                        if event.key == pygame.K_i and not self.edit_mode and not self.transitioning:
                            self.show_inventory = not self.show_inventory
                            if self.show_inventory: self.show_map = False 

                        if event.key == pygame.K_m and not self.edit_mode and not self.transitioning:
                            self.show_map = not self.show_map
                            if self.show_map: self.show_inventory = False

                        if event.key == pygame.K_l and self.edit_mode:
                            current_room = self.get_room(self.room_x, self.room_y)
                            current_room['particle'] = (current_room.get('particle', 0) + 1) % 3
                            self.setup_particles()

                        if event.key == pygame.K_n and self.edit_mode:
                            current_room = self.get_room(self.room_x, self.room_y)
                            current_room['music'] = (current_room.get('music', 0) + 1) % 7
                            
                        if event.key == pygame.K_e and not self.edit_mode and not self.transitioning:
                            if self.in_dialogue:
                                _, display_text, _ = self.get_current_dialogue_info()
                                
                                if not self.dialogue_finished:
                                    self.dialogue_char_index = len(display_text)
                                    self.dialogue_finished = True
                                else:
                                    self.dialogue_page += 1
                                    self.dialogue_char_index = 0.0
                                    self.dialogue_finished = False
                                    
                                    # CUANDO SE ACABAN LAS PÁGINAS DEL DIÁLOGO
                                    if self.dialogue_page >= len(self.dialogue_text):
                                        self.in_dialogue = False
                                        
                                        # --- EVENTO AL TERMINAR LA CONVERSACIÓN CON EL SAMURAI ---
                                        if self.interacting_npc and self.interacting_npc.name == "Samurai" and not self.game_events.get('espada_inicio'):
                                            self.trigger_event('espada_inicio')
                                            
                                            if "Katana" not in self.player.inventory:
                                                self.player.inventory["Katana"] = 0
                                            self.player.inventory["Katana"] += 1
                                            
                                            katana_img = self.item_images_dict.get("Katana")
                                            if katana_img:
                                                self.player.start_pickup(katana_img)
                                                if self.sfx_item: self.sfx_item.play()
                                                
                                            print("¡Has recibido una Espada del Jardinero Tomoji!")

                                        # --- EVENTO PRINCESA (PUENTE ABIERTO) ---
                                        if self.interacting_npc and self.interacting_npc.name == "Princess" and not self.game_events.get('puente_abierto'):
                                            self.trigger_event('puente_abierto')
                                            print("¡Has activado el evento puente_abierto al hablar con la Princesa!")
                                        
                                        if self.interacting_npc:
                                            if hasattr(self.interacting_npc, 'talked'):
                                                self.interacting_npc.talked = True
                                                
                                            self.interacting_npc.is_interacting = False
                                            self.interacting_npc = None

                            else:
                                interacted_with_chest = False
                                
                                if hasattr(self, 'chests'):
                                    reach = 40 * SCALE
                                    interact_rect = pygame.Rect(0, 0, reach, reach)
                                    
                                    if self.player.direction == 'up':
                                        interact_rect.midbottom = self.player.rect.center
                                    elif self.player.direction == 'down':
                                        interact_rect.midtop = self.player.rect.center
                                    elif self.player.direction == 'left':
                                        interact_rect.midright = self.player.rect.center
                                    elif self.player.direction == 'right':
                                        interact_rect.midleft = self.player.rect.center
                                        
                                    for chest in self.chests:
                                        # Si el cofre choca con nuestra zona de visión
                                        if interact_rect.colliderect(chest.rect):
                                            if not chest.opened:
                                                chest.open_chest()
                                                if hasattr(self, 'sfx_chest') and self.sfx_chest: 
                                                    self.sfx_chest.play()
                                                
                                                # Dar el Loot al jugador
                                                if chest.loot_id != -1 and chest.loot_id < len(ALL_ITEMS):
                                                    loot_name = ALL_ITEMS[chest.loot_id][1]
                                                    if loot_name not in self.player.inventory:
                                                        self.player.inventory[loot_name] = 0
                                                    self.player.inventory[loot_name] += 1
                                                    
                                                    loot_img = self.item_images_dict.get(loot_name)
                                                    if loot_img:
                                                        self.player.start_pickup(loot_img)
                                                        if self.sfx_item: self.sfx_item.play()
                                                        
                                            interacted_with_chest = True
                                            break
                                                
                                if interacted_with_chest:
                                    continue
                                
                                closest_npc = None
                                min_dist = 90
                                
                                for npc in list(self.npcs) + list(self.animals):
                                    dist = math.hypot(self.player.rect.centerx - npc.rect.centerx, self.player.rect.centery - npc.rect.centery)
                                    
                                    if dist < min_dist:
                                        min_dist = dist
                                        closest_npc = npc
                                
                                if closest_npc:
                                    self.in_dialogue = True
                                    self.interacting_npc = closest_npc
                                    self.interacting_npc.is_interacting = True
                                    self.dialogue_page = 0
                                    self.dialogue_char_index = 0.0
                                    self.dialogue_finished = False
                                    
                                    # --- CEREBRO CONVERSACIONAL (EVENTOS Y PRIORIDADES) ---
                                    npc_data = self.npc_dialogues.get(closest_npc.name, self.npc_dialogues.get('default', {'default': [["..."]]}))
                                    current_state = 'default'
                                    
                                    # Eventos de menor a mayor prioridad (el último sobreescribe a los anteriores)
                                    if self.game_events.get('espada_inicio') and 'espada_inicio' in npc_data:
                                        current_state = 'espada_inicio'
                                        
                                    if self.game_events.get('boss1_dead') and 'post_boss' in npc_data:
                                        current_state = 'post_boss'
                                        
                                    if self.game_events.get('boss2_dead') and 'post_boss2' in npc_data:
                                        current_state = 'post_boss2'
                                        
                                    if self.game_events.get('puente_abierto') and 'puente_abierto' in npc_data:
                                        current_state = 'puente_abierto'
                                        
                                    state_conversations = npc_data.get(current_state, [["..."]])
                                    progress_key = f"{closest_npc.name}_{current_state}"
                                    
                                    # 2. Si es la primera vez que hablamos en este estado (no está guardado)
                                    if progress_key not in self.npc_progress:
                                        self.dialogue_text = state_conversations[0]
                                        self.npc_progress[progress_key] = 0
                                            
                                    else:
                                        # 3. Ya habló la principal. Elegimos frase corta evitando la anterior
                                        last_idx = self.npc_progress[progress_key]
                                        
                                        if len(state_conversations) > 2:
                                            chosen_idx = random.randint(1, len(state_conversations) - 1)
                                            while chosen_idx == last_idx:
                                                chosen_idx = random.randint(1, len(state_conversations) - 1)
                                                
                                            self.dialogue_text = state_conversations[chosen_idx]
                                            self.npc_progress[progress_key] = chosen_idx
                                            
                                        elif len(state_conversations) == 2:
                                            self.dialogue_text = state_conversations[1]
                                            self.npc_progress[progress_key] = 1
                                            
                                        else:
                                            self.dialogue_text = state_conversations[0]
                            
                        if self.edit_mode and not self.transitioning:
                            teclas_capas = [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5, pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9, pygame.K_0]
                            for i, key in enumerate(teclas_capas):
                                if event.key == key:
                                    self.active_layer_index = i
                                    self.active_layer = self.layer_names[i]
                                    self.selected_tile_index = 0
                                    self.ui_scroll = 0
                                    self.door_mode = 0 
                                    
                            if event.key == pygame.K_q:
                                self.active_layer_index = (self.active_layer_index - 1) % len(self.layer_names)
                                self.active_layer = self.layer_names[self.active_layer_index]
                                self.selected_tile_index = 0
                                self.ui_scroll = 0
                                self.door_mode = 0
                                
                            if event.key == pygame.K_e:
                                self.active_layer_index = (self.active_layer_index + 1) % len(self.layer_names)
                                self.active_layer = self.layer_names[self.active_layer_index]
                                self.selected_tile_index = 0
                                self.ui_scroll = 0
                                self.door_mode = 0
                                    
                            if event.key == pygame.K_RIGHT:
                                self.room_x += 1
                                self.player.map_data = self.get_room(self.room_x, self.room_y)
                                self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
                                self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
                                self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
                                self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
                                self.items = self.get_items_for_room(self.room_x, self.room_y)
                                self.chests = self.get_chests_for_room(self.room_x, self.room_y)
                                self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)
                            elif event.key == pygame.K_LEFT:
                                self.room_x -= 1
                                self.player.map_data = self.get_room(self.room_x, self.room_y)
                                self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
                                self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
                                self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
                                self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
                                self.items = self.get_items_for_room(self.room_x, self.room_y)
                                self.chests = self.get_chests_for_room(self.room_x, self.room_y)
                                self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)
                            elif event.key == pygame.K_UP:
                                self.room_y -= 1
                                self.player.map_data = self.get_room(self.room_x, self.room_y)
                                self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
                                self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
                                self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
                                self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
                                self.items = self.get_items_for_room(self.room_x, self.room_y)
                                self.chests = self.get_chests_for_room(self.room_x, self.room_y)
                                self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)
                            elif event.key == pygame.K_DOWN:
                                self.room_y += 1
                                self.player.map_data = self.get_room(self.room_x, self.room_y)
                                self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
                                self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
                                self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
                                self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
                                self.items = self.get_items_for_room(self.room_x, self.room_y)
                                self.chests = self.get_chests_for_room(self.room_x, self.room_y)
                                self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)

                if event.type == pygame.MOUSEWHEEL and self.game_state == 'PLAYING' and self.edit_mode and mx >= MAP_PIXEL_WIDTH:
                    self.ui_scroll -= event.y * 30
                    self.ui_scroll = max(0, self.ui_scroll)

            # --- MANEJO DEL FUNDIDO A NEGRO ---
            if self.fade_dir != 0:
                self.fade_alpha += self.fade_dir * dt * 400
                if self.fade_alpha >= 255:
                    self.fade_alpha = 255
                    self.fade_dir = -1
                    if self.next_state:
                        self.game_state = self.next_state
                        self.next_state = None
                    if self.next_action:
                        self.next_action()
                        self.next_action = None
                elif self.fade_alpha <= 0:
                    self.fade_alpha = 0
                    self.fade_dir = 0

            # --- LÓGICA Y RENDERIZADO POR ESTADOS ---
            if self.game_state in ['MAIN_MENU', 'SLOT_MENU', 'CONFIRM_DELETE', 'EXTRAS_MENU', 'OPTIONS_MENU']:
                self.play_music('1 - Adventure Begin')
                self.menu_blocks.update(dt)
                self.menu_particles.update(dt)
                
                mouse_pressed = pygame.mouse.get_pressed()
                self.draw_menus(mx, my, mouse_clicked, mouse_pressed)

            # --- ESTADO DE CRÉDITOS ---
            elif self.game_state == 'CREDITS':
                self.play_music('15 - Credit Theme')
                
                self.screen.fill((12, 12, 15))
                self.credits_y -= dt * 60
                
                for i, line in enumerate(self.credits_text):
                    if line:
                        is_title = (i == 0)
                        f = self.title_font if is_title else self.font
                        c = (220, 50, 50) if is_title else (200, 200, 200)
                        txt_surf = f.render(line, True, c)
                        tx = (MAP_PIXEL_WIDTH - txt_surf.get_width()) // 2
                        ty = int(self.credits_y) + (i * 45)
                        self.screen.blit(txt_surf, (tx, ty))
                
                skip_txt = self.small_font.render("Pulsa ESC para volver", True, (100, 100, 100))
                self.screen.blit(skip_txt, (MAP_PIXEL_WIDTH - skip_txt.get_width() - 10, 10))
                
                last_y = int(self.credits_y) + (len(self.credits_text) * 45)
                if last_y < -50 and self.fade_dir == 0:
                    self.change_state('EXTRAS_MENU')

            # --- ESTADO DE CINEMÁTICA ---
            elif self.game_state == 'CINEMATIC':
                self.play_music('6 - Story') 
                
                self.cinematic_timer += dt
                
                self.draw_room(self.get_room(self.room_x, self.room_y), 0, 0, draw_player=True, npc_group=self.npcs, monster_group=self.monsters, item_group=self.items, block_group=self.blocks, particle_group=None, boss_group=self.bosses, chest_group=self.chests)
                
                overlay_alpha = 255
                if self.cinematic_timer > 30.0: 
                    overlay_alpha = max(0, 255 - int((self.cinematic_timer - 30.0) * 255 / 3.0))
                    if overlay_alpha <= 0:
                        self.game_state = 'PLAYING' # ¡Comienza el juego real!
                
                if overlay_alpha > 0:
                    black_surf = pygame.Surface((MAP_PIXEL_WIDTH, MAP_PIXEL_HEIGHT))
                    black_surf.fill((0,0,0))
                    black_surf.set_alpha(overlay_alpha)
                    self.screen.blit(black_surf, (0,0))
                
                if self.cinematic_timer > 6.0:
                    self.particles_group.update(dt)
                    for particle in self.particles_group:
                        self.screen.blit(particle.image, (particle.rect.x, particle.rect.y))
                
                if self.cinematic_timer < 30.0:
                    for i, text in enumerate(self.cinematic_quotes):
                        start_time = 3.0 + i * 4.0 
                        
                        if self.cinematic_timer > start_time:
                            text_alpha = min(255, int((self.cinematic_timer - start_time) * 255 / 2.5))
                            
                            if self.cinematic_timer > 25.0: 
                                text_alpha = max(0, 255 - int((self.cinematic_timer - 25.0) * 255 / 2.5))
                            
                            if text_alpha > 0:
                                txt_surf = self.font.render(text, True, (240, 240, 240))
                                txt_surf.set_alpha(text_alpha)
                                tx = (MAP_PIXEL_WIDTH - txt_surf.get_width()) // 2
                                
                                offset_y = 45 if i == len(self.cinematic_quotes) - 1 else 0
                                ty = int(MAP_PIXEL_HEIGHT * 0.28) + (i * 40) + offset_y
                                
                                self.screen.blit(txt_surf, (tx, ty))

            # -- ESTADO DE JUEGO EN CURSO ---
            elif self.game_state == 'PLAYING':
                if self.edit_mode and not self.transitioning:
                    self.handle_mouse_clicks()

                if self.show_inventory or self.show_map: 
                    pass
                elif not self.transitioning:
                    self.blocks.update(dt)
                    self.particles_group.update(dt)
                    if not self.in_dialogue:
                        old_frame = self.player.frame_index
                        was_attacking = self.player.attacking
                        was_rolling = self.player.rolling
                        has_sword = self.game_events.get('espada_inicio', False)
                        
                        self.player.update(dt, self.blocks, self.npcs, self.monsters, has_sword)

                        is_boss_room = any(boss.current_hp > 0 for boss in self.bosses.sprites())
                        
                        if is_boss_room:
                            self.play_music('17 - Fight')
                        else:
                            music_tracks = ['5 - Peaceful', '23 - Road', '37 - Dark Forest', '29 - Lament', '31 - Sunny', '36 - Village', '30 - Ruins']
                            #music_tracks = ['cerezos', 'camino', 'bosque', 'bambu', 'campos', 'ciudad', 'ruinas']
                            current_music_idx = self.get_room(self.room_x, self.room_y).get('music', 0)
                            self.play_music(music_tracks[current_music_idx])
                        
                            
                        if self.player.attacking and not was_attacking:
                            if self.sfx_sword: self.sfx_sword.play()

                        if self.player.rolling and not was_rolling:
                            if self.sfx_roll: self.sfx_roll.play()


                    self.npcs.update(dt, self.blocks) 
                    self.animals.update(dt, self.blocks)
                    self.monsters.update(dt, self.blocks)
                    self.bosses.update(dt, self.blocks, self.player.rect)
                    self.items.update(dt)
                    self.old_particles_group.update(dt)
                    
                    if not self.edit_mode:
                        
                        for item in self.items:
                            dist = math.hypot(self.player.rect.centerx - item.rect.centerx, self.player.rect.centery - item.rect.centery)
                            
                            if not self.player.picking_up and dist < 30:
                                if item.name not in self.player.inventory:
                                    self.player.inventory[item.name] = 0
                                self.player.inventory[item.name] += 1
                                
                                self.player.start_pickup(item.image)
                                
                                if self.sfx_item: self.sfx_item.play()
                                
                                item.map_data['item'][item.grid_y][item.grid_x] = -1
                                item.kill()
                                
                        if self.player.current_hp_quarters <= 0:
                            self.player.current_hp_quarters = self.player.max_hp_quarters
                            self.player.invulnerable_timer = 2.0 
                            self.in_dialogue = False
                            
                            self.room_x = self.checkpoint['rx']
                            self.room_y = self.checkpoint['ry']
                            self.player.rect.centerx = self.checkpoint['x']
                            self.player.rect.centery = self.checkpoint['y']
                            
                            self.player.map_data = self.get_room(self.room_x, self.room_y)
                            self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
                            self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
                            self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
                            self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
                            self.items = self.get_items_for_room(self.room_x, self.room_y)
                            self.chests = self.get_chests_for_room(self.room_x, self.room_y)
                            self.blocks = self.get_blocks_for_room(self.room_x, self.room_y)

                        if not self.in_dialogue:
                            for boss in self.bosses:
                                if not boss.talked:
                                    self.in_dialogue = True
                                    self.interacting_npc = boss
                                    boss.is_interacting = True
                                    self.dialogue_page = 0
                                    self.dialogue_char_index = 0.0
                                    self.dialogue_finished = False
                                    
                                    npc_data = self.npc_dialogues.get(boss.name, self.npc_dialogues.get('default', {'default': [["..."]]}))
                                    self.dialogue_text = npc_data.get('default', [["..."]])[0]
                                    
                                    self.player.walking = False
                                    self.player.image = self.player.animations_idle[self.player.direction][0]
                                    
                                    break
                        
                        if self.in_dialogue:
                            self.player.walking = False
                            self.player.image = self.player.animations_idle[self.player.direction][0]
                            
                            self.arrow_timer += dt * 5 
                            self.arrow_offset_y = math.sin(self.arrow_timer) * 3 * SCALE 
                            
                            _, display_text, _ = self.get_current_dialogue_info()
                            
                            if not self.dialogue_finished:
                                self.dialogue_char_index += self.dialogue_speed * dt
                                if self.dialogue_char_index >= len(display_text):
                                    self.dialogue_char_index = len(display_text)
                                    self.dialogue_finished = True
                        
                        for npc in list(self.npcs) + list(self.animals):
                            dist = math.hypot(self.player.rect.centerx - npc.rect.centerx, self.player.rect.centery - npc.rect.centery)
                            if dist < 90: 
                                if not npc.is_interacting:
                                    dx = self.player.rect.centerx - npc.rect.centerx
                                    dy = self.player.rect.centery - npc.rect.centery
                                    if abs(dx) > abs(dy):
                                        npc.direction = 'right' if dx > 0 else 'left'
                                    else:
                                        npc.direction = 'down' if dy > 0 else 'up'
                                    npc.walking = False
                                    npc.vel_x = 0
                                    npc.vel_y = 0

                                    if not npc.show_bubble:
                                        npc.show_bubble = True
                                        npc.bubble_y_offset = 15 * SCALE 
                                    else:
                                        npc.bubble_y_offset += (0 - npc.bubble_y_offset) * 10 * dt
                                    
                                    npc.bubble_timer += dt
                                    if npc.bubble_timer >= 0.2:
                                        npc.bubble_timer = 0
                                        npc.bubble_frame = (npc.bubble_frame + 1) % 4
                                else:
                                    npc.show_bubble = False
                            else:
                                npc.show_bubble = False

                        for monster in self.monsters.sprites():
                            dist = math.hypot(self.player.rect.centerx - monster.rect.centerx, self.player.rect.centery - monster.rect.centery)
                            
                            if dist < 250 and dist > 10: 
                                monster.is_chasing = True
                                monster.walking = True
                                monster.state_timer = 0.5
                                
                                dx_dist = self.player.rect.centerx - monster.rect.centerx
                                dy_dist = self.player.rect.centery - monster.rect.centery
                                
                                if dist != 0:
                                    monster.vel_x = (dx_dist / dist) * monster.speed
                                    monster.vel_y = (dy_dist / dist) * monster.speed
                                
                                if abs(monster.vel_x) > abs(monster.vel_y):
                                    monster.direction = 'right' if monster.vel_x > 0 else 'left'
                                else:
                                    monster.direction = 'down' if monster.vel_y > 0 else 'up'
                            else:
                                monster.is_chasing = False
                            
                            if self.player.get_hitbox().colliderect(monster.get_hitbox()):
                                self.player.take_damage(1)

                        for boss in self.bosses.sprites():
                            if self.player.get_hitbox().colliderect(boss.get_hitbox()):
                                self.player.take_damage(2) 

                        if self.player.attacking and not self.player.attack_hit:
                            if self.player.attack_frame == 1:
                                self.player.attack_hit = True
                                hit_something = False
                                
                                attack_rect = pygame.Rect(0, 0, 80, 80)
                                forward_reach = 10 
                                
                                if self.player.direction == 'up':
                                    attack_rect.midbottom = self.player.rect.center
                                    attack_rect.y -= forward_reach
                                elif self.player.direction == 'down':
                                    attack_rect.midtop = self.player.rect.center
                                    attack_rect.y += forward_reach
                                elif self.player.direction == 'left':
                                    attack_rect.midright = self.player.rect.center
                                    attack_rect.x -= forward_reach
                                elif self.player.direction == 'right':
                                    attack_rect.midleft = self.player.rect.center
                                    attack_rect.x += forward_reach
                                    
                                for monster in self.monsters.sprites():
                                    if attack_rect.colliderect(monster.get_hitbox()):
                                        monster.take_damage(1)
                                        hit_something = True
                                        
                                        if monster.current_hp <= 0:
                                            gx = monster.rect.x // (TILE_SIZE * SCALE)
                                            gy = monster.rect.y // (TILE_SIZE * SCALE)
                                            room_key = f"{self.room_x},{self.room_y}"
                                            self.rooms[room_key]['monster'][gy][gx] = -1

                                for boss in self.bosses.sprites():
                                    if attack_rect.colliderect(boss.get_hitbox()):
                                        if hasattr(boss, 'talked') and not boss.talked:
                                            boss.talked = True
                                            
                                        boss.take_damage(1)
                                        hit_something = True
                                        
                                        if boss.current_hp <= 0:
                                            if boss.name == 'GiantRacoon':
                                                self.trigger_event('boss1_dead')
                                            elif boss.name == 'GiantBamboo':
                                                self.trigger_event('boss2_dead')
                                            
                                            room_key = f"{self.room_x},{self.room_y}"
                                            if 'boss' in self.rooms[room_key]:
                                                self.rooms[room_key]['boss'][boss.grid_y][boss.grid_x] = -1

                                if hit_something and self.sfx_hit:
                                    self.sfx_hit.play()

                        current_room = self.get_room(self.room_x, self.room_y)
                        pc_x, pc_y = self.player.rect.center
                        g_col, g_row = pc_x // (TILE_SIZE * SCALE), pc_y // (TILE_SIZE * SCALE)
                        door_key = f"{g_col},{g_row}"
                        
                        if door_key in current_room['doors']:
                            door = current_room['doors'][door_key]
                            self.room_x = door['rx']
                            self.room_y = door['ry']
                            self.player.map_data = self.get_room(self.room_x, self.room_y)
                            self.player.rect.centerx = door['x']
                            self.player.rect.centery = door['y']
                            self.npcs = self.get_entities_for_room(self.room_x, self.room_y, 'npc', 'Character', NPC_LIST)
                            self.animals = self.get_entities_for_room(self.room_x, self.room_y, 'animal', 'Animals', ANIMAL_LIST)
                            self.monsters = self.get_entities_for_room(self.room_x, self.room_y, 'monster', 'Monster', MONSTER_LIST)
                            self.bosses = self.get_bosses_for_room(self.room_x, self.room_y)
                            self.items = self.get_items_for_room(self.room_x, self.room_y)
                            self.chests = self.get_chests_for_room(self.room_x, self.room_y)
                            self.blocks = self.get_blocks_for_room(self.room_x, self.room_y) 
                            self.setup_particles()
                            
                            self.checkpoint = {'rx': self.room_x, 'ry': self.room_y, 'x': self.player.rect.centerx, 'y': self.player.rect.centery}
                            
                    if self.player.rect.centerx > MAP_PIXEL_WIDTH:
                        self.start_transition('right')
                    elif self.player.rect.centerx < 0:
                        self.start_transition('left')
                    elif self.player.rect.centery > MAP_PIXEL_HEIGHT:
                        self.start_transition('down')
                    elif self.player.rect.centery < 0:
                        self.start_transition('up')
                else:
                    self.trans_progress += dt * 1.5 
                    if self.trans_progress >= 1.0:
                        self.trans_progress = 1.0
                        self.transitioning = False
                        self.player.map_data = self.get_room(self.room_x, self.room_y)
                        
                        self.checkpoint = {'rx': self.room_x, 'ry': self.room_y, 'x': self.player.rect.centerx, 'y': self.player.rect.centery}
                    
                    self.blocks.update(dt)
                    self.particles_group.update(dt)
                    self.old_blocks.update(dt)
                    self.npcs.update(dt)
                    self.old_npcs.update(dt)
                    self.monsters.update(dt)
                    self.old_monsters.update(dt)
                    self.items.update(dt)
                    self.old_items.update(dt)
                    
                    self.player.walking = True
                    self.player.animation_timer += dt
                    if self.player.animation_timer >= self.player.animation_speed:
                        self.player.animation_timer = 0
                        self.player.frame_index = (self.player.frame_index + 1) % len(self.player.animations_walk[self.trans_dir])
                    self.player.image = self.player.animations_walk[self.trans_dir][self.player.frame_index]
                    
                    walk_speed = 1
                    if self.trans_dir == 'right': self.player.rect.x += walk_speed
                    elif self.trans_dir == 'left': self.player.rect.x -= walk_speed
                    elif self.trans_dir == 'up': self.player.rect.y -= walk_speed
                    elif self.trans_dir == 'down': self.player.rect.y += walk_speed

                self.screen.fill((34, 139, 34)) 
                
                if not self.transitioning:
                    self.draw_room(self.get_room(self.room_x, self.room_y), 0, 0, draw_player=True, npc_group=list(self.npcs) + list(self.animals), monster_group=self.monsters, item_group=self.items, block_group=self.blocks, particle_group=self.particles_group, boss_group=self.bosses, chest_group=self.chests) 
                else:
                    p = self.trans_progress
                    if self.trans_dir == 'right':
                        old_off = (-int(p * MAP_PIXEL_WIDTH), 0)
                        new_off = (int((1-p) * MAP_PIXEL_WIDTH), 0)
                    elif self.trans_dir == 'left':
                        old_off = (int(p * MAP_PIXEL_WIDTH), 0)
                        new_off = (-int((1-p) * MAP_PIXEL_WIDTH), 0)
                    elif self.trans_dir == 'up':
                        old_off = (0, int(p * MAP_PIXEL_HEIGHT))
                        new_off = (0, -int((1-p) * MAP_PIXEL_HEIGHT))
                    elif self.trans_dir == 'down':
                        old_off = (0, -int(p * MAP_PIXEL_HEIGHT))
                        new_off = (0, int((1-p) * MAP_PIXEL_HEIGHT))
                    
                    self.draw_room(self.get_room(self.old_room_x, self.old_room_y), old_off[0], old_off[1], draw_player=False, npc_group=list(self.old_npcs) + list(self.old_animals), monster_group=self.old_monsters, item_group=self.old_items, block_group=self.old_blocks, particle_group=self.old_particles_group, boss_group=self.old_bosses, chest_group=self.old_chests) 
                    self.draw_room(self.get_room(self.room_x, self.room_y), new_off[0], new_off[1], draw_player=True, npc_group=list(self.npcs) + list(self.animals), monster_group=self.monsters, item_group=self.items, block_group=self.blocks, particle_group=self.particles_group, boss_group=self.bosses, chest_group=self.chests)

                if self.edit_mode:
                    self.draw_ui()
                    
                if not self.edit_mode and self.heart_frames:
                    total_hearts = self.player.max_hp_quarters // 4
                    margin_x = 10 * SCALE
                    margin_y = 10 * SCALE
                    spacing = 2 * SCALE

                    heart_w = self.heart_frames[0].get_width()
                    
                    for i in range(total_hearts):
                        quarters_for_this_heart = self.player.current_hp_quarters - (i * 4)
                        if quarters_for_this_heart < 0: quarters_for_this_heart = 0
                        elif quarters_for_this_heart > 4: quarters_for_this_heart = 4
                        hx = margin_x + i * (heart_w + spacing)
                        hy = margin_y
                        self.screen.blit(self.heart_frames[quarters_for_this_heart], (hx, hy))

                if not self.edit_mode and not self.transitioning:
                    for boss in self.bosses:
                        boss.draw_boss_ui(self.screen, self.name_font)

                if self.in_dialogue and self.dialogue_box_img and not self.edit_mode:
                    box_w = self.dialogue_box_img.get_width()
                    box_h = self.dialogue_box_img.get_height()
                    box_x = (MAP_PIXEL_WIDTH - box_w) // 2
                    box_y = MAP_PIXEL_HEIGHT - box_h - (10 * SCALE)
                    
                    self.screen.blit(self.dialogue_box_img, (box_x, box_y))
                    
                    text_offset_x = 2 * SCALE 
                    
                    display_name, display_text, display_faceset = self.get_current_dialogue_info()
                    
                    if display_faceset:
                        if self.faceset_box_img:
                            fbox_w = self.faceset_box_img.get_width()
                            fbox_h = self.faceset_box_img.get_height()
                            margin = (box_h - fbox_h) // 2
                            face_x = box_x + margin - (4 * SCALE)
                            face_y = box_y + margin + (4 * SCALE)
                            
                            face_w = display_faceset.get_width()
                            face_h = display_faceset.get_height()
                            fx = face_x + (fbox_w - face_w) // 2
                            fy = face_y + (fbox_h - face_h) // 2
                            self.screen.blit(display_faceset, (fx, fy))
                            text_offset_x = margin + fbox_w + (2 * SCALE)
                        else:
                            face_w = display_faceset.get_width()
                            face_h = display_faceset.get_height()
                            margin = (box_h - face_h) // 2
                            face_x = box_x + margin - (4 * SCALE)
                            face_y = box_y + margin + (4 * SCALE)
                            self.screen.blit(display_faceset, (face_x, face_y))
                            text_offset_x = margin + face_w + (2 * SCALE)

                        # Etiqueta con el nombre del NPC actual
                        real_name = self.npc_names.get(display_name, display_name)
                        name_surf = self.npc_name_font.render(real_name, True, (0, 0, 0))
                        name_x = face_x + (6 * SCALE) 
                        name_y = face_y - name_surf.get_height()
                        self.screen.blit(name_surf, (name_x, name_y))

                    max_text_width = box_w - text_offset_x - (25 * SCALE)
                    wrapped_lines = self.wrap_text(display_text, max_text_width)
                    
                    text_x = box_x + text_offset_x
                    start_text_y = box_y + (16 * SCALE)
                    line_spacing = 8 * SCALE 
                    
                    chars_to_draw = int(self.dialogue_char_index)
                    
                    if chars_to_draw == 0:
                        self.last_chars_drawn = 0
                    
                    if chars_to_draw > self.last_chars_drawn:
                        try:
                            if chars_to_draw % 2 == 0 and display_text[chars_to_draw - 1] != " ":
                                voice_num = self.npc_voices.get(display_name, 1) 
                                voice_idx = voice_num - 1 
                                
                                if 0 <= voice_idx < len(self.sfx_voices) and self.sfx_voices[voice_idx]:
                                    self.sfx_voices[voice_idx].stop() 
                                    self.sfx_voices[voice_idx].play()
                                    
                        except IndexError: pass
                        self.last_chars_drawn = chars_to_draw
                    
                    for idx, line in enumerate(wrapped_lines):
                        if chars_to_draw <= 0:
                            break
                        line_to_draw = line[:chars_to_draw]
                        text_surf = self.dialogue_font.render(line_to_draw, True, (0, 0, 0))
                        text_y = start_text_y + (idx * line_spacing)
                        self.screen.blit(text_surf, (text_x, text_y))
                        chars_to_draw -= (len(line) + 1)

                    if self.dialogue_finished and self.arrow_img:
                        arr_w = self.arrow_img.get_width()
                        arr_h = self.arrow_img.get_height()
                        arr_x = box_x + box_w - arr_w - (10 * SCALE)
                        arr_y = box_y + box_h - arr_h - (10 * SCALE) + self.arrow_offset_y
                        self.screen.blit(self.arrow_img, (arr_x, arr_y))

                if self.show_inventory and not self.edit_mode:
                    self.draw_inventory(mx, my) 
                elif self.show_map and not self.edit_mode:
                    self.draw_world_map()

            if self.fade_alpha > 0:
                self.fade_surf.set_alpha(int(self.fade_alpha))
                self.screen.blit(self.fade_surf, (0, 0))

            pygame.display.flip()

if __name__ == "__main__":
    game = Game()
    game.run()