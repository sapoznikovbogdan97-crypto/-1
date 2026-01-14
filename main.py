import arcade

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600


class RecoveryGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, "Welcome Back!")
        arcade.set_background_color(arcade.color.BLACK)

        # Списки спрайтов
        self.all_sprites = arcade.SpriteList()

        # Создаем объекты
        self.star = arcade.Sprite(":resources:images/items/star.png", scale=0.8)
        self.star.center_x = 400
        self.star.center_y = 300
        self.star.angle = 0
        self.star.change_angle = 2
        self.scale_speed = 0.005
        self.max_scale = 1
        self.min_scale = 0.5
        self.star.change_x = 2.6
        self.star.change_y = 2
        self.all_sprites.append(self.star)

        # Переменные для анимации
        self.scale_speed = 0.01

    def on_draw(self):
        self.clear()
        self.all_sprites.draw()

    def on_update(self, delta_time):
        # 1. Вращение
        self.star.angle += self.star.change_angle

        # 2. Пульсация (допиши логику здесь)
        current_s = self.star.scale[0]
        # ... твой код ...
        new_scale = current_s + self.scale_speed

        if new_scale >= self.max_scale or new_scale <= self.min_scale:
            self.scale_speed *= -1
        self.star.scale = new_scale

        self.star.center_x += self.star.change_x
        self.star.center_y += self.star.change_y
        if self.star.left > SCREEN_WIDTH:
            self.star.right = 0
        if self.star.bottom > SCREEN_HEIGHT:
            self.star.top = 0

    def on_key_press(self, key, modifiers):
        # 3. Управление (допиши здесь)
        pass


if __name__ == "__main__":
    game = RecoveryGame()
    arcade.run()