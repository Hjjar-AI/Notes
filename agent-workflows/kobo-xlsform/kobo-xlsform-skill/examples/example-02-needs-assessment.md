# Example 2: Humanitarian Needs Assessment

Assessing household needs after a crisis.

## Key decisions

- **Scope**: Household-level assessment
- **Repeat**: One repeat group per household member
- **Skip logic**: Disability section only if disability exists
- **Multi-select**: Multiple needs can apply
- **GPS**: Record household location

## survey

```tsv
type	name	label::Arabic (ar)	required	relevant	constraint	constraint_message::Arabic (ar)	appearance
today	assessment_date	تاريخ التقييم
begin_group	g_household	بيانات الأسرة							field-list
text	head_name	اسم رب الأسرة	yes
integer	family_size	حجم الأسرة	yes		. >= 1 and . <= 50	أدخل رقماً بين 1 و50
select_one gender	head_gender	جنس رب الأسرة	yes
text	phone	رقم الهاتف			regex(., '^[0-9]{7,11}$')	رقم هاتف غير صحيح	numbers
geopoint	household_gps	موقع الأسرة_GPS
end_group
begin_repeat	r_members	أفراد الأسرة
text	member_name	اسم الفرد	yes
integer	member_age	العمر	yes		. >= 0 and . <= 120	العمر غير صحيح
select_one gender	member_gender	الجنس	yes
select_one yes_no	member_disability	هل يوجد إعاقة؟	yes
select_one disability	member_disability_type	نوع الإعاقة	yes	${member_disability}='yes'
end_repeat
begin_group	g_needs	احتياجات الأسرة							field-list
select_multiple need_type	primary_need	الاحتياج الأساسي	yes
select_multiple need_type	secondary_need	احتياجات إضافية		${primary_need} != ''
text	other_need	احتياج آخر (اكتب)
begin_group	g_food	احتياجات الغذاء							field-list
select_one yes_no	food_sufficient	هل الطعام كافٍ لشهر؟	yes
integer	days_no_food	عدد الأيام بدون طعام		${food_sufficient}='no'	. >= 0 and . <= 31	أدخل رقماً بين 0 و31
end_group
begin_group	g_shelter	احتياجات الإيواء							field-list
select_one shelter_type	current_shelter	نوع الإيواء الحالي	yes
select_one yes_no	shelter_damaged	هل الإيواء متضرر؟	yes
select_one yes_no	needs_shelter_kit	هل تحتاج طقم إيواء؟	${shelter_damaged}='yes'
end_group
end_group
```

## choices

```tsv
list_name	name	label::Arabic (ar)
yes_no	yes	نعم
yes_no	no	لا
gender	male	ذكر
gender	female	أنثى
disability	visual	بصرية
disability	hearing	سمعية
disability	speech	نطقية
disability	motor	حركية
disability	mental	عقلية
disability	multiple	متعددة
need_type	food	غذاء
need_type	water	ماء
need_type	shelter	مأوى
need_type	health	صحة
need_type	education	تعليم
need_type	protection	حماية
need_type	wash	ماء وصرف صحي
need_type	cash	نقد
shelter_type	own_house	منزل خاص
shelter_type	rented	مستأجر
shelter_type	shelter_center	مركز إيواء
shelter_type	relative	مع قريب
shelter_type	outdoor	في العراء
```

## settings

```tsv
form_title	form_id	version	default_language	style
Needs Assessment	needs_assessment	1	Arabic (ar)	pages
```
