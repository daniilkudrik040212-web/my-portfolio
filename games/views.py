from django.shortcuts import render, get_object_or_404, redirect
from .models import Game, Score

def game_list(request):
    query = request.GET.get('q', '')
    genre = request.GET.get('genre', '')

    games = Game.objects.all()
    if query:
        games = games.filter(title__icontains=query)
    if genre:
        games = games.filter(genre__icontains=genre)

    genres = Game.objects.values_list('genre', flat=True).distinct()
    return render(request, 'games/game_list.html', {'games': games, 'genres': genres, 'query': query})

def game_detail(request, pk):
    game = get_object_or_404(Game, pk=pk)

    if request.method == 'POST':
        player_name = request.POST.get('player_name')
        points = request.POST.get('points')
        if player_name and points:
            Score.objects.create(game=game, player_name=player_name, points=int(points))
        return redirect('game_detail', pk=game.pk)

    scores = game.scores.all()[:10]
    return render(request, 'games/game_detail.html', {'game': game, 'scores': scores})

