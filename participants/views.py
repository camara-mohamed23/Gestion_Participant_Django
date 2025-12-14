from django.shortcuts import render, redirect, get_object_or_404
from .models import Participant
from .forms import ParticipantForm

def participant_list(request):
    q = request.GET.get("q", "")
    participants = Participant.objects.all().order_by("id")
    if q:
        participants = participants.filter(name__icontains=q)
    return render(request, "participants/list.html", {"participants": participants, "q": q})

def participant_create(request):
    if request.method == "POST":
        form = ParticipantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("participant_list")
    else:
        form = ParticipantForm()
    return render(request, "participants/form.html", {"form": form, "title": "Ajouter un participant"})

def participant_update(request, pk):
    participant = get_object_or_404(Participant, pk=pk)
    if request.method == "POST":
        form = ParticipantForm(request.POST, instance=participant)
        if form.is_valid():
            form.save()
            return redirect("participant_list")
    else:
        form = ParticipantForm(instance=participant)
    return render(request, "participants/form.html", {"form": form, "title": "Modifier un participant"})

def participant_delete(request, pk):
    participant = get_object_or_404(Participant, pk=pk)
    if request.method == "POST":
        participant.delete()
        return redirect("participant_list")
    return render(request, "participants/confirm_delete.html", {"participant": participant})
