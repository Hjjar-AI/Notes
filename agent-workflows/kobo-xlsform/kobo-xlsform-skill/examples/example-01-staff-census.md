# Example 1: Staff Census (One-Time)

A one-time census of all current staff at an organization.

## Key decisions

- **Scope**: One-time snapshot of current staff only
- **Status list**: Only active statuses (on_duty, secondment, assignment, paid_leave, unpaid_leave, delegation, loan, at_disposal, suspended, released)
- **No history**: Do not include resigned, retired, deceased, expelled
- **Census date**: Add `today` field as `census_date`
- **Deduplication**: Use national ID or employee number as unique key

## survey (key rows)

```tsv
type	name	label::Arabic (ar)	required	relevant	constraint	constraint_message::Arabic (ar)	appearance	hint::Arabic (ar)
today	census_date	تاريخ التعداد
begin_group	g_personal	البيانات الشخصية							field-list
text	first_name	الاسم الأول	yes
text	father_name	اسم الأب	yes
text	last_name	النسبة	yes
calculate	full_name							concat(${first_name}, ' ', ${father_name}, ' ', ${last_name})
note	full_name_note	الاسم الثلاثي: ${full_name}
text	mother_name	اسم ونسبة الأم	yes
select_one nationality	nationality	الجنسية	yes
text	national_id	الرقم الوطني	${nationality}='syrian'		regex(., '^[0-9]{11}$')	الرقم الوطني يجب أن يكون 11 رقماً	numbers
select_one gender	gender	الجنس	yes
date	birth_date	تاريخ الولادة	yes		. < today()	تاريخ الولادة غير صحيح
select_one blood	blood_type	زمرة الدم
select_one yes_no	has_disability	هل توجد إعاقة؟	yes
select_one disability	disability_type	نوع الإعاقة	yes	${has_disability}='yes'
end_group
begin_group	g_contact	الاتصال							field-list
text	mobile	الموبايل	yes		regex(., '^09[0-9]{8}$')	يجب أن يبدأ بـ 09 ويتكون من 10 أرقام	numbers
text	home_phone	هاتف المنزل	numbers
text	sham_cash	رقم شام كاش			regex(., '^[0-9]{16}$')	16 رقماً بالضبط	numbers
end_group
begin_group	g_job	البيانات الوظيفية							field-list
select_one category	category	الفئة	yes
select_one contract	contract_type	مثبت / عقد	yes
select_one status	job_status	الحالة الوظيفية	yes
select_one appointment	appointment_type	نوع التعيين	yes
text	job_title	المسمى الوظيفي	yes
text	current_work	العمل المسند إليه	yes
end_group
begin_group	g_dates	التواريخ							field-list
date	appointment_date	تاريخ التعيين			. <= today()	لا يمكن أن يكون في المستقبل
date	hospital_start	تاريخ المباشرة			. >= ${appointment_date}	يجب أن يكون بعد التعيين
end_group
```

## choices (key rows)

```tsv
list_name	name	label::Arabic (ar)
yes_no	yes	نعم
yes_no	no	لا
gender	male	ذكر
gender	female	أنثى
status	on_duty	على رأس عمله
status	secondment	ندب
status	assignment	تكليف
status	paid_leave	إجازة بأجر
status	unpaid_leave	إجازة بلا أجر
status	delegation	إيفاد
status	loan	إعارة
status	at_disposal	تحت التصرف
status	suspended	كف يد
status	released	تفريغ
```

## settings

```tsv
form_title	form_id	version	default_language	style
Staff Census	staff_census	1	Arabic (ar)	pages
```
