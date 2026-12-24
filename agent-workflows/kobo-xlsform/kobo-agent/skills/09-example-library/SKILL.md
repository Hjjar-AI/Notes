---
name: 09-example-library
description: Ready-to-adapt generic example forms — staff/employee census, site inspection with GPS and photos, household survey with roster repeats, multilingual consent micro-form. Project-agnostic templates.
---

# Example library (adapt, don't assume)

## A. Staff census (generic organization)

survey
```tsv
type	name	label::Arabic (ar)	required	relevant	constraint	constraint_message::Arabic (ar)	appearance	calculation
start	start
end	end
begin_group	g_basic	البيانات الأساسية							field-list
text	employee_id	الرقم الوظيفي	yes
text	first_name	الاسم الأول	yes
text	father_name	اسم الأب	yes
text	last_name	النسبة	yes
calculate	full_name								concat(${first_name}, ' ', ${father_name}, ' ', ${last_name})
note	full_name_note	الاسم الثلاثي: ${full_name}
date	birth_date	تاريخ الولادة	yes		. <= today()	تاريخ غير صحيح
select_one gender	gender	الجنس	yes
text	national_id	الرقم الوطني		regex(., '^[0-9]{11}$')	أدخل 11 رقماً		numbers
text	mobile	الموبايل	yes		regex(., '^0[0-9]{9}$')	صيغة الرقم غير صحيحة		numbers
end_group
begin_group	g_job	البيانات الوظيفية							field-list
select_one contract_type	contract_type	نوع العقد	yes
select_one job_status	job_status	الحالة الوظيفية	yes
text	job_title	المسمى الوظيفي	yes
date	start_date	تاريخ المباشرة	yes		${birth_date} = '' or int((. - ${birth_date}) div 365.25) >= 18	العمر عند المباشرة يجب أن يكون 18 على الأقل
date	leave_end	نهاية الإجازة الحالية		${job_status}='on_leave'	. >= today()	الإجازة الحالية يجب أن تنتهي في المستقبل
select_one review_status	review_status	حالة المراجعة	yes
end_group
```

choices
```tsv
list_name	name	label::Arabic (ar)
gender	male	ذكر
gender	female	أنثى
contract_type	permanent	دائم
contract_type	temporary	مؤقت
job_status	active	على رأس العمله
job_status	on_leave	في إجازة
job_status	seconded	منتدب
review_status	draft	مسودة
review_status	approved	معتمد
```

settings
```tsv
form_title	form_id	version	default_language	style
استمارة بيانات الموظفين	staff_census_v1	1	Arabic (ar)	pages
```

## B. Site inspection (GPS + photo + rating)

```tsv
type	name	label::Arabic (ar)	required	parameter
geopoint	site_location	موقع المنشأة	yes
select_one site_type	site_type	نوع المنشأة	yes
select_multiple issues	الملاحظات	yes
image	issue_photo	صورة توضيحية		${issues}!=''
range	cleanliness	النظافة (1–5)	yes	start=1 end=5 step=1
range	safety	السلامة (1–5)	yes	start=1 end=5 step=1
calculate	avg_score				(${cleanliness} + ${safety}) div 2
note	score_note	متوسط التقييم: ${avg_score}
```

## C. Household survey (roster repeat — see skill 06)

```tsv
type	name	label::Arabic (ar)	required	repeat_count
integer	member_count	عدد أفراد الأسرة	yes
begin_repeat	members	بيانات الأفراد		${member_count}
text	member_name	الاسم	yes
integer	member_age	العمر	yes
select_one sex	member_sex	الجنس	yes
end_repeat
calculate	entered		count(${members})
note	check	تم إدخال ${entered} أفراد
```

Add a region cascade (skill 04) before the roster for location coding.

## D. Multilingual consent micro-form

settings: `default_language = Arabic (ar)`

```tsv
type	name	label::Arabic (ar)	label::English (en)	required
note	intro	هذا الاستبيان سري ويستخدم لأغراض البحث فقط	This survey is confidential and used for research only
acknowledge	consent	أوافق على المشاركة	I agree to participate	yes
text	full_name	الاسم	Full name	yes
note	thanks	شكراً لوقتك	Thank you for your time
```

## How to adapt

- Replace list contents and regex lengths with the real country/org values.
- Delete what you don't need — shorter forms produce cleaner data.
- Combine patterns across examples (roster + cascade + review field).
