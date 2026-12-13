from django import forms


class TopicSearchForm(forms.Form):
    name = forms.CharField(
        max_length=255,
        required=False,
        label="",
        widget=forms.TelInput(
            attrs={"placeholder": "Search by topic name..."}
        )
    )
