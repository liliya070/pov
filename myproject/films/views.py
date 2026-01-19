from django.shortcuts import render


from .models import Film

from django.db.models import Q

def index(request):

    query = request.GET.get('q', '').strip()

    films = Film.objects.all()

    if query:

        films = films.filter(

            Q(title__icontains=query) |

            Q(director__icontains=query) |

            Q(genre__icontains=query)

        )

    context = {'films': films, 'query': query}

    return render(request, 'films/index.html', context)

def advanced_search(request):

    films = Film.objects.all()

    title = request.GET.get('title', '').strip()

    director = request.GET.get('director', '').strip()

    genre = request.GET.get('genre', '').strip()

    year_from = request.GET.get('year_from', '').strip()

    year_to = request.GET.get('year_to', '').strip()

    rating_min = request.GET.get('rating_min', '').strip()

    rating_max = request.GET.get('rating_max', '').strip()

    duration_min = request.GET.get('duration_min', '').strip()

    duration_max = request.GET.get('duration_max', '').strip()



    if title:

        films = films.filter(title__icontains=title)

    if director:

        films = films.filter(director__icontains=director)

    if genre:

        films = films.filter(genre__icontains=genre)

    if year_from.isdigit():

        films = films.filter(year__gte=int(year_from))

    if year_to.isdigit():

        films = films.filter(year__lte=int(year_to))

    try:

        if rating_min:

            films = films.filter(rating__gte=float(rating_min))

        if rating_max:

            films = films.filter(rating__lte=float(rating_max))

    except ValueError:

        pass  # некорректный ввод рейтинга — игнорируем

    try:

        if duration_min:

            films = films.filter(duration__gte=int(duration_min))

        if duration_max:

            films = films.filter(duration__lte=int(duration_max))

    except ValueError:

        pass



    context = {'films': films, 'params': request.GET}

    return render(request, 'films/advanced_search.html', context)
