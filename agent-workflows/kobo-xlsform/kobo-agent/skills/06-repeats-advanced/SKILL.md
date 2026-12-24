---
name: 06-repeats-advanced
description: Repeat groups for rosters (household members, children, line items), repeat_count, math across repeats (sum/count), indexed-repeat, and export implications.
---

# Repeat groups

## Roster with a known count

```tsv
type	name	label::Arabic (ar)	required	repeat_count
integer	member_count	عدد أفراد الأسرة	yes
begin_repeat	members	بيانات الأفراد		${member_count}
text	member_name	اسم الفرد	yes
integer	member_age	العمر	yes
select_one sex	member_sex	الجنس	yes
end_repeat
```

`repeat_count = ${member_count}` gives exactly that many entries — best for
census-style data. Omit `repeat_count` for an open list with an "add" button.

## Math across a repeat (place AFTER `end_repeat`)

```tsv
type	name	calculation
calculate	total_age	sum(${members}/member_age)
calculate	entered	count(${members})
note	check	تم إدخال ${entered} من ${member_count} أفراد
```

Pull one specific entry (e.g. first member's name):

```tsv
type	name	calculation
calculate	first_name	indexed-repeat(${member_name}, ${members}, 1)
```

## Rules and warnings

- **Exports:** each repeat becomes its **own sheet** in XLS exports, linked to
  the parent row by a set of index keys (`_index`, parent table refs). Tell
  users this before they design reports.
- Avoid nesting repeats more than two levels — exports get hard to read.
- Fields inside a repeat are only visible to expressions inside the same
  iteration, except the aggregate functions shown above.
- Filters inside repeats can reference the parent row, e.g.
  `choice_filter` using `${../region}` (verify syntax in current docs).
- Long open repeats on slow devices: keep per-iteration questions few.
