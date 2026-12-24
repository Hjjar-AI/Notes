# Example 4: Household Demographics Survey

Collecting household demographic and socioeconomic data.

## Key decisions

- **Scope**: Household survey with member-level detail
- **Repeat**: Household members in a repeat group
- **Multi-select**: Multiple income sources, multiple assets
- **Cascading**: Governorate → District → Sub-district
- **Auto-calculation**: Age from birth date, household size from repeat count

## survey

```tsv
type	name	label::Arabic (ar)	required	relevant	constraint	constraint_message::Arabic (ar)	appearance
today	survey_date	تاريخ المسح
begin_group	g_location	الموقع							field-list
select_one governorate	gov	المحافظة	yes
select_one district	dist	المنطقة	yes	${gov}!=''			governorate=${gov}
select_one subdist	subdist	البلدة	yes	${dist}!=''			district=${dist}
text	address	العنوان التفصيلي	yes
geopoint	gps	إحداثيات GPS
end_group
begin_group	g_household	بيانات الأسرة							field-list
text	head_name	اسم رب الأسرة	yes
select_one gender	head_gender	جنس رب الأسرة	yes
integer	head_age	عمر رب الأسرة	yes		. >= 15 and . <= 120	العمر غير صحيح
select_one marital	marital_status	الوضع العائلي	yes
integer	household_size	عدد أفراد الأسرة	yes		. >= 1 and . <= 50	أدخل رقماً بين 1 و50
select_one shelter_type	shelter_type	نوع السكن	yes
select_one tenure	tenure	ملكية السكن	yes
end_group
begin_repeat	r_members	أفراد الأسرة
text	member_name	اسم الفرد	yes
integer	member_age	العمر	yes		. >= 0 and . <= 120	العمر غير صحيح
select_one gender	member_gender	الجنس	yes
select_one relation	member_relation	صلة القرابة	yes
select_one yes_no	member_school	هل يدرس؟	yes
select_one yes_no	member_work	هل يعمل؟	yes
select_one yes_no	member_disability	هل يوجد إعاقة؟	yes
end_repeat
begin_group	g_economic	الوضع الاقتصادي							field-list
select_multiple income_source	income_sources	مصادر الدخل	yes
integer	monthly_income	الدخل الشهري (ل.س)			. >= 0	الدخل غير صحيح
select_multiple asset_list	assets	الممتلكات
select_one yes_no	food_sufficient	هل الطعام كافٍ لشهر؟	yes
select_one yes_no	access_water	هل لديهم ماء نظيف؟	yes
select_one yes_no	access_health	هل لديهم وصول للرعاية الصحية؟	yes
end_group
```

## choices

```tsv
list_name	name	label::Arabic (ar)	governorate
yes_no	yes	نعم
yes_no	no	لا
gender	male	ذكر
gender	female	أنثى
marital	married	متزوج / ــة
marital	single	عازب / ــة
marital	divorced	مطلق / ــة
marital	widowed	أرمل / ــة
shelter_type	house	منزل
shelter_type	apartment	شقة
shelter_type	tent	خيمة
shelter_type	rented	مستأجر
shelter_type	relative	مع قريب
tenure	owned	ملك
tenure	rented	إيجار
tenure	relative	مع قريب
tenure	temporary	مؤقت
relation	head	رب الأسرة
relation	wife	زوجة
relation	son	ابن
relation	daughter	ابنة
relation	father	أب
relation	mother	أم
relation	brother	أخ
relation	sister	أخت
relation	grandchild	حفيد
relation	other	آخر
income_source	salary	راتب
income_source	trade	تجارة
income_source	farming	زراعة
income_source	remittance	تحويلات
income_source	aid	مساعدات
income_source	pension	معاش
income_source	other	آخر
asset_list	land	أرض
asset_list	house	منزل
asset_list	car	سيارة
asset_list	livestock	مواشي
asset_list	equipment	معدات
asset_list	other	آخر
governorate	damascus	دمشق
governorate	rif_dimashq	ريف دمشق
governorate	aleppo	حلب
governorate	idlib	إدلب
governorate	hama	حماة
governorate	homs	حمص
governorate	tartus	طرطوس
governorate	latakia	اللاذقية
governorate	deir_ezzor	دير الزور
governorate	raqqa	الرقة
governorate	hasakah	الحسكة
governorate	daraa	درعا
governorate	sweida	السويداء
governorate	quneitra	القنيطرة
district	d01	مركز المدينة	damascus
district	d02	ريف المدينة	damascus
district	a01	مركز حلب	aleppo
district	a02	ريف حلب	aleppo
district	i01	مركز إدلب	idlib
district	i02	ريف إدلب	idlib
subdist	s01	بلدة 1	d01
subdist	s02	بلدة 2	d01
subdist	s03	بلدة 3	d02
subdist	s04	بلدة 4	a01
subdist	s05	بلدة 5	a02
subdist	s06	بلدة 6	i01
```

## settings

```tsv
form_title	form_id	version	default_language	style
Household Survey	household_survey	1	Arabic (ar)	pages
```
