from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

from django.db.models import Q

from .models import Item
from .forms import ItemForm, ContactForm


# HOME PAGE
def home(request):

    return render(request, 'core/home.html')


# BROWSE ITEMS - READ
def browse(request):

    items = Item.objects.all()

    search = request.GET.get('search', '')

    if search:
        items = items.filter(
            Q(title__icontains=search) |
            Q(category__icontains=search) |
            Q(location__icontains=search)
        )

    return render(
        request,
        'core/browse.html',
        {'items': items}
    )


# POST ITEM - CREATE
@login_required
def post_item(request):

    if request.method == 'POST':

        form = ItemForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            item = form.save(commit=False)

            item.user = request.user

            item.save()

            messages.success(request, 'Item posted successfully!')

            return redirect('browse')

    else:

        form = ItemForm()

    return render(
        request,
        'core/post_item.html',
        {'form': form}
    )


# DASHBOARD
@login_required
def dashboard(request):

    items = Item.objects.filter(
        user=request.user
    )

    return render(
        request,
        'core/dashboard.html',
        {'items': items}
    )


# EDIT ITEM - UPDATE
@login_required
def edit_item(request, id):

    item = get_object_or_404(
        Item,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        form = ItemForm(
            request.POST,
            request.FILES,
            instance=item
        )

        if form.is_valid():

            form.save()

            messages.success(request, 'Item updated successfully!')

            return redirect('dashboard')

    else:

        form = ItemForm(instance=item)

    return render(
        request,
        'core/post_item.html',
        {'form': form}
    )


# DELETE ITEM - DELETE
@login_required
def delete_item(request, id):

    item = get_object_or_404(
        Item,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        item.delete()

        messages.success(request, 'Item deleted successfully!')

        return redirect('dashboard')

    return render(
        request,
        'core/delete_item.html',
        {'item': item}
    )


# CONTACT PAGE
def contact(request):

    if request.method == 'POST':

        form = ContactForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(request, 'Message sent successfully!')

            return redirect('contact')

    else:

        form = ContactForm()

    return render(
        request,
        'core/contact.html',
        {'form': form}
    )


# USER REGISTRATION
def signup(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(request, 'Account created successfully!')

            return redirect('login')

    else:

        form = UserCreationForm()

    return render(
        request,
        'registration/signup.html',
        {'form': form}
    )
