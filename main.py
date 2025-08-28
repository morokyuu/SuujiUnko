import sys
import pygame
import time
from font import FontRenderer
import numpy as np

WIDTH, HEIGHT = 640, 480
FPS = 30

WHITE = (255, 255, 255)
GRAY = (170, 170, 170)
BLACK = (0, 0, 0)
BLUE = (100, 100, 255)

class SuujiDisp:
    def __init__(self,screen):
        font_name = "./font/meiryo.ttc"
        self.fnt_spd = FontRenderer(screen,font_name=font_name,font_size=70)
        self.fnt_yomi = FontRenderer(screen,font_name=font_name,font_size=30)

    def draw(self,kazu):
        meter_pos = (int(WIDTH*0.17),int(HEIGHT*0.7))
        self.fnt_spd.draw_center(f"{kazu}",meter_pos)
        self.fnt_yomi.draw_center("うんこ の かず",(meter_pos[0],meter_pos[1]+85))


def circular(kazu, r=50, center=(0,0)):
    th = np.linspace(0, np.pi * 2, kazu + 1)
    x = r * np.cos(th) + center[0]
    y = r * np.sin(th) + center[1]
    pos = [(int(p), int(q)) for p, q in zip(list(x), list(y))]
    return pos,x,y

def blit_scale_image(screen, image, pos, ratio):
    base_size = image.get_size()
    scaled_size = (base_size[0]*ratio, base_size[1]*ratio)
    scaled = pygame.transform.scale(image, scaled_size)
    image_rect = scaled.get_rect(center=(pos[0],pos[1]))
    screen.blit(scaled, image_rect)


class Unko:
    def __init__(self, screen):
        self.screen = screen
        self.image = pygame.image.load("unko.png").convert_alpha()
        self.image_size = self.image.get_size()
        self.kazu = 0
        self.DELAY = 3
        self.delay = 0

    def put(self):
        if self.delay > 0:
            self.delay -= 1
        else:
            self.delay = self.DELAY
            self.kazu += 1

    def remove(self):
        if self.delay > 0:
            self.delay -= 1
        else:
            self.delay = self.DELAY
            self.kazu -= 1
            self.kazu = max(self.kazu, 0)

    def draw(self):
        k1000 = self.kazu // 1000 % 10
        k100 = self.kazu // 100 % 10
        k10 = self.kazu // 10 % 10
        k1 = self.kazu % 10

        if k100:
            pos100, x, y = circular(k100,150,(WIDTH//2,HEIGHT//2))
            for x,y in pos100:
                blit_scale_image(self.screen, self.image, (x, y), 1.3)
        if k10:
            pos10, x, y = circular(k10,100,(WIDTH//2,HEIGHT//2))
            for x,y in pos10:
                blit_scale_image(self.screen, self.image, (x, y), 0.9)
        if k1:
            pos1, x1, y1 = circular(k1,50,(WIDTH//2,HEIGHT//2))
            for x,y in pos1:
                blit_scale_image(self.screen, self.image, (x, y), 0.5)


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT),pygame.SRCALPHA)
        pygame.display.set_caption("うんこ かぞえ")
        self.clock = pygame.time.Clock()

        self.running = True
        self.kazu = 0
        self.suuji_disp = SuujiDisp(self.screen)
#        self.res_display = ResultDisplay(self.screen)
#        self.sign_display = SignDisplay(self.screen)

#        self.snd_bell = SoundPlayer("./sound/Bell.mp3")
#        self.snd_bell.play()
#        self.landscp = Landscape(self.screen)
        self.unko = Unko(self.screen)


    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()

        self.cleanup()
        print("cleanup")

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_q]:
            self.running = False

        if keys[pygame.K_UP]:
            self.unko.put()
        elif keys[pygame.K_DOWN]:
            self.unko.remove()

    def update(self):
        #self.landscp.update(self.kazu)
        pass


    def draw(self):
        self.screen.fill((0, 0, 0))

        self.unko.draw()
        ## landscape
        #self.landscp.draw()

        ## kazu meter
        self.suuji_disp.draw(self.unko.kazu)

        pygame.display.flip()

    def cleanup(self):
        self.stc.stop()
        pygame.quit()
        self.motor.close()
        print("quit")
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()


