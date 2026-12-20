from django.db import models 

class Game(models.Model):
    title = models.CharField(max_length=100, verbose_name="название")
    genre = models.CharField(max_length=50, verbose_name="жанр")
    description = models.TextField(verbose_name="описание")
    controls = models.TextField(verbose_name="управление", default="стрелки / пробел")
    link = models.URLField(verbose_name="ссылка на игру", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Score(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='scores')
    player_name = models.CharField(max_length=50, verbose_name="никнейм")
    points = models.IntegerField(verbose_name="очки")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-points']

    def __str__ (self):
        return f"{self.player_name} - {self.points}"
