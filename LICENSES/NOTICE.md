# مصادر وتراخيص المكوّنات

| المكوّن | المصدر | الترخيص | ما الذي تغيّر |
|---|---|---|---|
| `scripts/dicom/*.py` (ما عدا `serien_uebersicht.py`) | K-Dense-AI/scientific-agent-skills، `skills/pydicom/scripts`، commit `c21d13b3cc2894680229ba9959a53281acb9200e` | MIT (`K-Dense-MIT.md`) | بلا تعديل |
| `references/dicom/*.md` | نفس المستودع، `skills/pydicom` (SKILL.md v1.4 + references) | MIT | مترجمة للعربية مع مصطلحات ألمانية، مكثّفة في أجزاء إنشاء/تغليف DICOM، ومربوطة بقواعد hospital |
| `references/datenbanken/` (abfrage، abrufvertrag، auswahl + ١٥ بطاقة سريرية) | نفس المستودع، `skills/database-lookup` (SKILL.md v1.8 + references) | MIT | مترجمة كاملة، مع أولوية المصادر الألمانية وتنبيهات الربط |
| `references/datenbanken/` (٤١ بطاقة بحثية) | نفس المستودع، `skills/database-lookup/references` | MIT | رأس عربي مضاف؛ النص الإنكليزي الأصلي بلا تعديل |
| `scripts/dicom/serien_uebersicht.py` | مكتوب لهذه السكل | — | جديد: جدول Serien بـallowlist ضيّقة لمقارنة السيديات |
| بنية `eval/` و`scripts/validate_skill.py` و`references/imaging-protocol.md` | مكيّفة من clinical-assistant | CC-BY-4.0 | موسّعة بحالات ومحاور طبقة الأدوات |

القواعد المحذوفة من database-lookup (خارج النطاق الطبي وعلوم الحياة): المالية والاقتصاد (FRED،
Federal Reserve، BEA، BLS، World Bank، ECB، Treasury، Alpha Vantage، Data Commons)، الفلك والفيزياء
(NASA، Exoplanet Archive، NIST، SDSS، SIMBAD)، البيئة والطقس (USGS، NOAA، EPA، OpenWeatherMap)،
المواد والبلورات (Materials Project، COD)، البراءات والإيداعات (USPTO، SEC EDGAR)، والإحصاءات
السكانية (US Census، Eurostat).
