from django.shortcuts import get_object_or_404, redirect, render
from .models import Meme


def meme_feed(request):
    # CREATE: создание нового мема
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        image = request.FILES.get("image")

        if title and image:
            Meme.objects.create(
                title=title,
                description=description,
                image=image,
            )
            return redirect("meme_feed")

    memes = Meme.objects.all()
    return render(request, "memes/feed.html", {"memes": memes})


def edit_meme(request, pk):
    # READ + UPDATE: получаем мем и обновляем данные
    meme = get_object_or_404(Meme, pk=pk)

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        new_image = request.FILES.get("image")

        if title:
            meme.title = title
            meme.description = description

            if new_image:
                if meme.image:
                    meme.image.delete(save=False)
                meme.image = new_image

            meme.save()
            return redirect("meme_feed")

    return render(request, "memes/edit.html", {"meme": meme})


def like_meme(request, pk):
    if request.method == "POST":
        meme = get_object_or_404(Meme, pk=pk)
        meme.likes += 1
        meme.save(update_fields=["likes"])
    return redirect("meme_feed")


def delete_meme(request, pk):
    # DELETE: удаляем файл с диска и запись из БД
    if request.method == "POST":
        meme = get_object_or_404(Meme, pk=pk)
        if meme.image:
            meme.image.delete(save=False)
        meme.delete()
    return redirect("meme_feed")