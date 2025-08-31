from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact
from .form import ContactForm

# List all contacts
def contact_list(request):
    contacts = Contact.objects.all()
    return render(request, 'contacts/contact_list.html', {'contacts': contacts})

# Add new contact
def add_contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact_list')
    else:
        form = ContactForm()
    return render(request, 'contacts/add_contact.html', {'form': form})

# Search contact
def search_contact(request):
    query = request.GET.get('q')
    contacts = Contact.objects.filter(name__icontains=query) if query else []
    return render(request, 'contacts/search_contact.html', {'contacts': contacts, 'query': query})

# Delete contact
def delete_contact(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    contact.delete()
    return redirect('contact_list')

