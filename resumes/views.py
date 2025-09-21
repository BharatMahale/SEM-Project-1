from django.shortcuts import render, redirect, get_object_or_404
from .forms import ResumeForm, ExperienceFormSet, EducationFormSet, SkillFormSet
from .models import Resume

def create_resume(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST)
        if form.is_valid():
            resume = form.save()
            exp_fs = ExperienceFormSet(request.POST, instance=resume, prefix='exp')
            edu_fs = EducationFormSet(request.POST, instance=resume, prefix='edu')
            skill_fs = SkillFormSet(request.POST, instance=resume, prefix='skill')
            if exp_fs.is_valid() and edu_fs.is_valid() and skill_fs.is_valid():
                exp_fs.save()
                edu_fs.save()
                skill_fs.save()
                return redirect('preview', pk=resume.pk)
            else:
                resume.delete()
        else:
            resume = Resume()
            exp_fs = ExperienceFormSet(request.POST, instance=resume, prefix='exp')
            edu_fs = EducationFormSet(request.POST, instance=resume, prefix='edu')
            skill_fs = SkillFormSet(request.POST, instance=resume, prefix='skill')
    else:
        form = ResumeForm()
        dummy = Resume()  
        exp_fs = ExperienceFormSet(instance=dummy, prefix='exp')
        edu_fs = EducationFormSet(instance=dummy, prefix='edu')
        skill_fs = SkillFormSet(instance=dummy, prefix='skill')

    return render(request, 'resumes/resume_form.html', {
        'form': form,
        'exp_fs': exp_fs,
        'edu_fs': edu_fs,
        'skill_fs': skill_fs
    })

def preview(request, pk):
    resume = get_object_or_404(Resume, pk=pk)
    return render(request, 'resumes/resume_preview.html', {'r': resume})
