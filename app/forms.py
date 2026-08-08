from django import forms
from app.models import*

class TopicForm(forms.Form):
    topicname=forms.CharField()

class WebpageForm(forms.Form):
    topicname=forms.ModelChoiceField(queryset=Topic.objects.all())
    name=forms.CharField()
    url=forms.URLField()
    mobile=forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={'placeholder': 'Enter mobile number'})
    )
    email=forms.EmailField()
    #botcatcher=forms.CharField(widget=forms.TextInput,required=False)
    botcatcher=forms.CharField(widget=forms.HiddenInput,required=False)
    def clean_botcatcher(self):
        botcatcher=self.cleaned_data['botcatcher']
        if len(botcatcher)>0:
            raise forms.ValidationError('bot catched')

class AccessRecordForm(forms.Form):
    name=forms.ModelChoiceField(queryset=Webpage.objects.all(),required=False)
    author = forms.CharField(required=False)
    date=forms.DateField(required=False)
class TopicModelForm(forms.ModelForm):
    class Meta:
        model=Topic
        fields='__all__'
class WebpageModelForm(forms.ModelForm):
    class Meta:
        model=Webpage
        fields='__all__'
        #fields=['topic_name']
        #widgets={'topic_name:forms.RadioSelect}
        help_texts={'topic_name':'Select any topic'}
        labels={'name':'WebpageName'}
    reEnterEmail=forms.EmailField()
    def clean(self):
        #self is Holding ModelFormObject with data
        e=self.cleaned_data['email']
        re=self.cleaned_data['reEnterEmail']
        if e!=re:
            raise forms.ValidationError('emails not matched')
        return self.cleaned_data
class AccessRecordModelForm(forms.ModelForm):
    class Meta:
        model=AccessRecord
        fields='__all__'
