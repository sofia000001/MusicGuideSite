from django.shortcuts import render, redirect


def home(request):
    return render(request, 'catalog/home.html')


def genres_list(request):
    genres = ['rock', 'jazz', 'pop', 'classical', 'electronic']
    return render(request, 'catalog/genres.html', {'genres': genres})


def genre_detail(request, genre_slug):
    sort_param = request.GET.get('sort', '')
    page_param = request.GET.get('page', '1')

    if sort_param:
        print(f"[DEBUG] GET-параметр sort: {sort_param}")
    if page_param:
        print(f"[DEBUG] GET-параметр page: {page_param}")

    albums = [
        {'id': 1, 'title': 'Dark Side of the Moon', 'year': 1973},
        {'id': 2, 'title': 'Abbey Road', 'year': 1969},
        {'id': 3, 'title': 'Thriller', 'year': 1982},
    ]

    return render(request, 'catalog/genre_detail.html', {
        'genre': genre_slug,
        'albums': albums,
        'sort': sort_param
    })


def album_detail(request, genre_slug, album_id):
    tracks = [
        {'number': 1, 'title': 'Track 1', 'duration': '3:45'},
        {'number': 2, 'title': 'Track 2', 'duration': '4:20'},
        {'number': 3, 'title': 'Track 3', 'duration': '5:10'},
    ]

    return render(request, 'catalog/album_detail.html', {
        'genre': genre_slug,
        'album_id': album_id,
        'album_title': f'Album #{album_id}',
        'tracks': tracks
    })


def archive_by_year(request, year):
    if year < 1950:
        print(f"[DEBUG] Год {year} < 1950. Редирект на главную.")
        return redirect('home')

    return render(request, 'catalog/archive.html', {'year': year})