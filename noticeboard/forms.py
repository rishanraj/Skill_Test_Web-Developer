import os
from datetime import date
from django import forms
from .models import Notice

class NoticeForm(forms.ModelForm):
    class Meta:
        model = Notice
        fields = ['title', 'body', 'contact_email', 'department', 'category', 'publish_date', 'attachment']
        # TODO (Q5a): Extend fields to include department (optional), category (RadioSelect),
        # publish_date (DateInput with type='date'), and attachment (file upload).

        widgets = {
            'category': forms.RadioSelect(),
            'publish_date': forms.DateInput(attrs = {'type': 'date', 'class': 'form-control'}),
        }

    # TODO (Q5b): Add clean_contact_email() enforcing @gauhati.ac.in domain.

        def clean_contact_email(self):
            email = self.clean_date.get('contact_email', '').strip()
            if not email.lower().endswith('@gauhati.ac.in'):
                raise forms.ValidationError('Contact email should be a @gauhati.ac.in email')
            return email
        
    # TODO (Q5c): Add clean_attachment() enforcing PDF/JPG/PNG (check extension + magic bytes!) and <= 2 MB.

        def clean_attachment(self):
            file = self.cleaned_data.get('attachment')
            if not file:
                return file

            if file.size > 2 * 1024 * 1024:
                raise forms.ValidationError("Attachment size should be under 2 MB")

            ext = os.path.splitfile(file.name)[1].lower()
            if ext not in ['pdf', 'jpg', 'png']:
                raise forms.ValidationError("Please upload the correct file type which should be under PDF, JPG, PNG")

            header = file.ready(8)
            file.seek(0)
            if not (
                header.startswith(b'%PDF-')
                or header.startswith(b'\xff\xd8\xff')
                or header.startswith(b'\x89PNG\r\n\x1a\n')
            ):
                raise forms.ValidationError("The uploaded file is an invalid pdf, jpg or png")

    # TODO (Q5d): Add clean_publish_date() enforcing today or later.

        def clean_publish_date():
            pub_date = forms.cleaned_date.get('publish_date')
            if pub_date and pub_date < date.today():
                raise forms.ValidationError("Date must be today or later, not in the past")
            return pub_date
