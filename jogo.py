import pygame, time

pygame.init()
tela = pygame.display.set_mode((800, 600))
relogio = pygame.time.Clock()

class Jogador(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("tester2.png").convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.center = (400, 300)

        self.velocidade = 5

        self.olhando_para = "direita"
        self.ultima_direcao_horizontal = "direita"

        # "pulo" = pode pular, "caindo" = não pode pular, "pulando" = está pulando no momento e não pode ter efeito de gravidade
        self.status_pulo = "pulo"
        self.forca_pula = 5

        self.cooldown_ataque = 500
        self.ultimo_ataque = 0
    
    def update(self):
        teclas = pygame.key.get_pressed()

        
        if teclas[pygame.K_a] and self.rect.x >=0:
            self.rect.x -= self.velocidade

            self.ultima_direcao_horizontal = "esquerda"
            self.olhando_para = "esquerda"

        if teclas[pygame.K_d] and self.rect.x <=777:
            self.rect.x += self.velocidade
            
            self.ultima_direcao_horizontal = "direita"
            self.olhando_para = "direita"

        if teclas[pygame.K_w] and self.rect.y >= 0:
            self.rect.y -= self.velocidade
            self.olhando_para = "cima"
        if teclas[pygame.K_s] and not jogador_tela.colliderect(chao):
            self.olhando_para = "baixo"

    def gravidade(self, personagem, colisao_com):
        if not personagem.colliderect(colisao_com):
            self.rect.y += int(self.velocidade)
            return True
        return False
        
    def ataque(self):
        agora = pygame.time.get_ticks()

        if agora - self.ultimo_ataque >= self.cooldown_ataque:
            self.ultimo_ataque = agora
            print("Atacou")
            return True
        return False

# Tamanho da "mão" ou "espada" do Tester
LARG_H = 50
ALT_H = 50

def criar_hitbox(jogador):
    # Pega o centro do jogador para alinhar a hitbox
    pos_x = jogador.rect.centerx
    pos_y = jogador.rect.centery

    if jogador.olhando_para == "direita":
        # X encostado na direita, Y centralizado na altura
        return pygame.Rect(jogador.rect.right, pos_y - ALT_H/2, LARG_H, ALT_H)
    
    elif jogador.olhando_para == "esquerda":
        # X recuado à esquerda, Y centralizado na altura
        return pygame.Rect(jogador.rect.left - LARG_H, pos_y - ALT_H/2, LARG_H, ALT_H)
    
    elif jogador.olhando_para == "cima":
        # X centralizado na largura, Y acima do topo
        return pygame.Rect(pos_x - LARG_H/2, jogador.rect.top - ALT_H, LARG_H, ALT_H)
    
    elif jogador.olhando_para == "baixo":
        # X centralizado na largura, Y abaixo do pé
        return pygame.Rect(pos_x - LARG_H/2, jogador.rect.bottom, LARG_H, ALT_H)
    

rodando = True
jogador1 = Jogador()
tela.fill((30,30,30))
pygame.draw.rect(tela, (0, 255, 0), (0, 453, 800, 10))
hitbox_ataque_jogador = None

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1:
                if jogador1.ataque():
                    hitbox_ataque_jogador = criar_hitbox(jogador1)
    
    teclas = pygame.key.get_pressed()

    
    tela.fill((30,30,30))

    jogador1.update()

    chao = pygame.draw.rect(tela, (0, 255, 0), (0, 453, 800, 10))
    retangulo_teste = pygame.draw.rect(tela, (255,0,0), (200, 410, 20, 25))
    jogador_tela = tela.blit(jogador1.image, jogador1.rect)

    if hitbox_ataque_jogador:
        if hitbox_ataque_jogador.colliderect(retangulo_teste):
            print("O retangula sentiu a pressão")

    if jogador1.olhando_para == "cima" and not teclas[pygame.K_w]:
        jogador1.olhando_para = jogador1.ultima_direcao_horizontal

    if jogador1.gravidade(jogador_tela, chao):
        tela.fill((30,30,30))
        chao = pygame.draw.rect(tela, (0, 255, 0), (0, 453, 800, 10))
        retangulo_teste = pygame.draw.rect(tela, (255,0,0), (200, 410, 20, 25))
        jogador_tela = tela.blit(jogador1.image, jogador1.rect)

    if hitbox_ataque_jogador:
        pygame.draw.rect(tela, (255, 0, 0), hitbox_ataque_jogador, 2)
    
    pygame.display.flip()
    relogio.tick(60)
    hitbox_ataque_jogador = None

pygame.quit()
