# Example 3: Disease Surveillance Report

Weekly disease reporting from health facilities.

## Key decisions

- **Scope**: One report per week per facility
- **Multi-select**: Multiple diseases can be reported
- **Auto-calculation**: Total cases calculated automatically
- **Repeat**: One repeat per disease reported

## survey

```tsv
type	name	label::Arabic (ar)	required	relevant	constraint	constraint_message::Arabic (ar)	appearance
today	report_date	تاريخ التقرير
begin_group	g_facility	بيانات المنشأة							field-list
text	facility_name	اسم المنشأة	yes
select_one governorate	facility_gov	المحافظة	yes
select_one facility_type	facility_type	نوع المنشأة	yes
integer	report_week	أسبوع التقرير	yes		. >= 1 and . <= 52	أدخل رقماً بين 1 و52
integer	report_year	سنة التقرير	yes		. >= 2020 and . <= int(format-date(today(), '%Y'))	السنة غير صحيحة
end_group
begin_group	g_cases	الحالات							field-list
begin_repeat	r_diseases	المرض المسجل
select_one disease_list	disease_name	اسم المرض	yes
integer	male_cases	حالات ذكور	yes		. >= 0 and . <= 10000	العدد غير صحيح
integer	female_cases	حالات إناث	yes		. >= 0 and . <= 10000	العدد غير صحيح
integer	deaths	وفيات		. >= 0 and . <= 10000	الوفيات غير صحيح
integer	referrals	تحويلات		. >= 0 and . <= 10000	التحويلات غير صحيح
image	lab_report	تقرير المختبر
end_repeat
integer	total_cases	إجمالي الحالات	calculate		male_cases + female_cases
end_group
begin_group	g_notes	ملاحظات							field-list
text	notes	ملاحظات إضافية							multiline
image	supporting_doc	مستند داعم
end_group
```

## choices

```tsv
list_name	name	label::Arabic (ar)
facility_type	hospital	مستشفى
facility_type	health_center	مركز صحي
facility_type	health_post	مكتب صحي
facility_type	clinic	عيادة
governorate	damascus	دمشق
governorate	aleppo	حلب
governorate	homs	حمص
governorate	hama	حماة
governorate	idlib	إدلب
governorate	daraa	درعا
governorate	deir_ezzor	دير الزور
governorate	raqqa	الرقة
governorate	hasakah	الحسكة
governorate	tartus	طرطوس
governorate	latakia	اللاذقية
governorate	sweida	السويداء
governorate	quneitra	القنيطرة
governorate	rif_dimashq	ريف دمشق
disease_list	cholera	كوليرا
disease_list	measles	حصبة
disease_list	polio	شلل الأطفال
disease_list	dengue	حمى الضنك
disease_list	malaria	ملاريا
disease_list	tb	سل
disease_list	covid19	كوفيد 19
disease_list	leishmaniasish	جلد المكثور
```

## settings

```tsv
form_title	form_id	version	default_language	style
Disease Surveillance Report	disease_surveillance	1	Arabic (ar)	pages
```
