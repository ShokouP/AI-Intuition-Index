# 神经症的定义与模型

[AI直觉索引](../INDEX.md) · [English](NEUROSIS.en.md) · [双语来源表](neurosis-sources.csv) · [大问题 T5](../BIG_QUESTIONS/T5.md)

**两个人都说“能再核对一次吗？”** 一个发现证明里可能漏了条件。另一个已经核对过全部条件，仍想听到某个人亲口说“可以停了”。一个要的是证据，一个要的是许可。下一轮也可能推翻我们的初读。

这份资料从一句话能承载几种关系出发，回到一个更难的问题。**当表面行动相同，什么证据能把不同的生成过程区分开？**

## 先读这四处

| 想找的定义 | 推荐起点 | 读时抓住的区别 |
|---|---|---|
| 神经症在精神分析中指什么 | [弗洛伊德，1924](https://lutecium.org/ftp/Freud/pdf/1924_neurosis_and_psychosis.pdf#page=1) · [霍妮，1937](https://api.pageplace.de/preview/DT0400.9781136341571_A23829140/preview-9781136341571_A23829140.pdf#page=29) | 内部冲突怎样形成一个代价高昂、却有局部作用的妥协 |
| 主体怎样出现在话语里 | [本维尼斯特](https://web.vu.lt/flf/n.kersyte/files/2023/02/Benveniste-Emile_Subjectivity-in-Language.pdf#page=2) · [拉康，1956](https://recherche-lacan.gnipl.fr/2013/08/07/liii-les-psychoses-1955-1956-lecon-du-21-mars-1956/) · [中文访谈](https://ptext.nju.edu.cn/info/1180/5598.htm) | 能说出“我”、能向“你”提出要求、由一个未说出的问题组织行动，是三种不同的主张 |
| 人能不能改变既有结构 | [萨特](https://www.pileface.com/sollers/IMG/pdf/Sartre_repond_in_Arc.pdf#page=3) · [康吉莱姆](https://www.ias-research.net/wp-content/uploads/2018/02/Canguilhem_Normal_Pathological.pdf#page=12) | 一段关系怎样维持旧规则，又能否让新的规则出现 |
| 数学到底解释了哪一步 | [早期计算机模拟](https://www.sciencedirect.com/science/article/abs/pii/0022249664900124) · [冲突模型](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.01264/full) · [转移模型](https://openscholar.huji.ac.il/sites/default/files/itzik-fradkin/files/a_bayesian_model_of_ocd_-_postprint.pdf#page=40) | 生成相似行为、给出机制参数和验证机制，各需不同证据 |

**资料范围**　2026-12-12 整理的跨学科导读。61 条是阅读条目，含原典的不同讲次、概念说明、模型和反例。每条给出中文转述和查找位置。另列的 [63 条 AI 研究](SOURCES.md)沿用原编号。这个专题向 T0、T5 提供问题和控制条件，尚无 Twinkle 模型实验或临床结论。

**证据标签**　“段落”核对了标明的段落或公式，“词典/规范”查阅相应条目，“二手”通过研究者的解释定位，“摘要”只按摘要收录。文献表采用文本写作、讲授或所列版本的年份，网络资料可能修订。部分文献页有访问限制，可用篇名、DOI 和页码查找。

## C · 先分清五个容易混用的词

**神经症**（neurosis）是跨时代变义的总称。**神经质**（neuroticism）在大五人格中是连续特质。**神经症性人格组织**是某种理论中的结构层次。**强迫性神经症**是精神分析传统的概念。**强迫症**（OCD）有单独的现代临床要求。后面的核查研究只覆盖后一领域的某些行为。

| 编号 | 来源与定位 | 定义、适用范围或发现 |
|---|---|---|
| C01 | **American Psychological Association** · 2018 · [APA Dictionary of Psychology · neurosis](https://dictionary.apa.org/neurosis)<br>Entry, updated 19 April | **neurosis** · 词典/规范<br>词典沿用一个历史大类，涉及显著焦虑或其他痛苦体验，并介绍精神分析的冲突解释。两者分属描述和解释两个层次。 |
| C02 | **American Psychological Association** · 2018 · [APA Dictionary of Psychology · neuroticism](https://dictionary.apa.org/neuroticism)<br>Entry, sense 3 | **neuroticism** · 词典/规范<br>大五人格里的神经质是一个连续的特质维度。量表分数不等于神经症的诊断或拉康的结构。 |
| C03 | **World Health Organization** · 2025 · [ICD-11 Reference Guide](https://icdcdn.who.int/icd11referenceguide/en-2025-01/refguide.pdf#page=430)<br>§3.15, Table 1, ICD-10 F40–F48, printed p. 428 | **neurotic, stress-related and somatoform disorders** · 词典/规范<br>旧版 F40–F48 是含多个疾病的章内分组。跨版本比较应查分组和具体条目，不能直接拿历史大类当单一疾病。 |
| C04 | **World Health Organization** · 2024 · [Clinical Descriptions and Diagnostic Requirements for ICD-11 Mental, Behavioural and Neurodevelopmental Disorders](https://www.who.int/publications/i/item/9789240077263)<br>CDDR, groupings for anxiety or fear-related disorders and obsessive-compulsive or related disorders | **ICD-11 CDDR** · 词典/规范<br>现行分类分别列出焦虑或恐惧相关障碍、强迫及相关障碍等。旧称强迫性神经症与今天的强迫症要逐项比较。 |
| C05 | **W. Schneider et al.** · 2008 · [Operationalized Psychodynamic Diagnosis in Planning and Evaluating the Psychotherapeutic Process](https://pubmed.ncbi.nlm.nih.gov/18985302/) · [DOI](https://doi.org/10.1007/s00406-008-5014-2)<br>Abstract, five axes of OPD | **OPD-2** · 摘要<br>这版操作化精神动力学诊断将患病体验与治疗条件、人际关系、冲突、结构和症状分轴描述。观察到症状并未测完其他四轴。 |
| C06 | **S. Doering et al.** · 2013 · [Reliability and Validity of the German Version of the Structured Interview of Personality Organization (STIPO)](https://link.springer.com/article/10.1186/1471-244X-13-210) · [DOI](https://doi.org/10.1186/1471-244X-13-210)<br>Background and seven dimensions of the interview | **personality organization** · 段落<br>在克恩伯格的框架中，神经症水平指人格组织层次。该访谈考察认同、客体关系、防御与现实检验等多项表现，不能从某个口头习惯直接赋级。 |

## H · 从疾病分类到适应、冲突和意义

库伦问哪些现象可以归在一起，雅内追问哪种能力先受影响，阿德勒关心症状保护了什么。蒂利希和弗兰克尔进一步区分存在焦虑、意义冲突与疾病。读 H09–H10 时还要换一次研究对象，动物实验中的历史命名有明确边界。

| 编号 | 来源与定位 | 定义、适用范围或发现 |
|---|---|---|
| H01 | **William Cullen** · 1785 · [First Lines of the Practice of Physic](https://www.scielo.br/j/rlpf/a/PFKZw3RdBnvypTMdfRcgDVv/?lang=en)<br>Part II, §§1090–1092, reprinted in 2010 | **neuroses / nervous diseases** · 段落<br>库伦把原发病不伴发热、不能归于局部病变的感觉或运动异常列入一个广义神经疾病门类。这是十八世纪的分类，范围包括痉挛。 |
| H02 | **Pierre Janet** · 1909 · [Les Névroses](https://fr.wikisource.org/wiki/Les_N%C3%A9vroses_%28Janet%29/Deuxi%C3%A8me_Partie/Chapitre_V)<br>Deuxième partie, chapitre V, §4 | **évolution des fonctions** · 段落<br>雅内认为，神经症影响一项功能中仍在发展的部分，尤其妨碍人根据新的内外情境调整行动。已熟练的活动可以保留。 |
| H03 | **Alfred Adler** · 1929 · [Problems of Neurosis. A Book of Case-Histories](https://adler.school/archivo/adler/original/1929%20Problems%20of%20Neurosis)<br>Ch. I, opening and final paragraphs, and ch. V on private logic | **style of life / safeguard** · 段落<br>阿德勒追问症状维持了哪种生活方式。在他的个案解释中，回避考验可以保护优越感、减轻失败的威胁。这种功能解释不说明当事人有意装病。 |
| H04 | **Daryl Sharp on C. G. Jung** · 1991 · [Jung Lexicon](https://www.jungpage.org/learn/jung-lexicon)<br>Entry on neurosis, citing Collected Works 17 §204 and 18 §§383, 389 | **dissociation / complexes** · 二手<br>据夏普整理，荣格从情结引起的人格内部冲突与分离理解神经症，也把某些症状解释为心理系统试图恢复平衡。尝试调节未必成功。 |
| H05 | **Erich Fromm** · 1954 · [The Psychology of Normalcy](https://fromm-online.org/wp-content/uploads/fromm-titles/1954a-eng.pdf#page=2)<br>Dissent 1, pp. 140–142 | **socially patterned defect** · 段落<br>弗洛姆区分社会共同塑造的局限和个体显露的神经症。群体接纳可能让局限不易察觉，普遍一致本身不足以判定健康。 |
| H06 | **Paul Tillich, via Boston University’s Paul Tillich Resources** · 1952 · [The Courage to Be](https://people.bu.edu/wwildman/tillich/resources/review_tillich-paul_couragetobe.htm)<br>Review by JL of the 2000 edition, discussing pp. 68–69 | **existential anxiety / self-affirmation** · 二手<br>蒂利希把存在焦虑视为人生的基本处境。他用神经症描述一种应对方式，即为求安全，把自我肯定限制在少数固定条件之内。 |
| H07 | **Viktor E. Frankl** · 1962 · [Man’s Search for Meaning](https://www.panarchy.org/frankl/meaning.html)<br>Part II, Existential Frustration and Noögenic Neuroses, online excerpt | **noögenic neuroses** · 段落<br>弗兰克尔把一类神经症联系到价值冲突和意义追寻受阻。他明确指出，有冲突、有痛苦或追问意义，本身都不足以判作疾病。 |
| H08 | **Georges Canguilhem** · 2009 · [The Normal and the Pathological](https://www.ias-research.net/wp-content/uploads/2018/02/Canguilhem_Normal_Pathological.pdf#page=12)<br>Knowledge of Life, ch. 6, English edition, pp. 132–133 | **normative power** · 段落<br>康吉莱姆讨论人能否在环境改变时修订旧规范、建立新规范。这是审视健康与病理的一般哲学参照，未给出神经症的专门定义。 |
| H09 | **Ivan P. Pavlov** · 1927 · [Conditioned Reflexes](https://psychclassics.yorku.ca/Pavlov/lecture17)<br>Lecture XVII, pp. 290–292, Shenger-Krestovnikova’s experiment | **experimental neurosis** · 段落<br>巴甫洛夫报告，一只犬在区分越来越相似的圆和椭圆时，先前学会的辨别反应也受损，并出现明显躁动。他称之为神经症。这是动物实验中的历史用语。 |
| H10 | **Susan Mineka and John F. Kihlstrom** · 1978 · [Unpredictable and Uncontrollable Events: A New Perspective on Experimental Neurosis](https://www.ocf.berkeley.edu/~jfkihlstrom/PDFs/1970s/1978/Mineka%26K_ExpNeurosis78.pdf#page=1)<br>Journal of Abnormal Psychology 87, pp. 256, 261–263 | **predictability / controllability** · 段落<br>两位作者重读动物实验，提出关键事件变得不可预测或不可控制的解释，特别区分从来不能预测与原本能预测、后来失去预测能力。这是竞争性假说。 |

## F · 防御、冲突与症状怎样相连

在弗洛伊德的移情神经症模型里，症状既让某种冲动以替代形式出现，也留下防御的痕迹。这就是“妥协形成”的双重约束。霍妮追问在什么文化条件下，这种妥协要付出过高代价。

| 编号 | 来源与定位 | 定义、适用范围或发现 |
|---|---|---|
| F01 | **Sigmund Freud** · 1894 · [The Neuro-Psychoses of Defence](https://www.lutecium.org/ftp/Freud/pdf/1894_the_neuro_psychoses_of_defence.pdf#page=3)<br>Part I, incompatible ideas and conversion | **Abwehr** · 段落<br>早期防御理论从难以相容的表象出发，讨论表象和情感如何分离或转向。这里解释的是几类不同症状的形成。 |
| F02 | **Sigmund Freud** · 1909 · [Notes Upon a Case of Obsessional Neurosis](https://s3.amazonaws.com/arena-attachments/423697/5e2a3fb2d5db79593e4ec15448c36cc4.pdf#page=2210)<br>Part II, doubt, memory and ambivalence | **Zweifel / Zwang** · 段落<br>在“鼠人”个案的理论讨论中，弗洛伊德把爱恨冲突、怀疑和强迫联系起来。怀疑可以扩展到已经办完的事。个案解释不能确立普遍因果。 |
| F03 | **Sigmund Freud** · 1914 · [Remembering, Repeating and Working-Through](https://marcuse.faculty.history.ucsb.edu/classes/201/articles/1914FreudRemembering.pdf#page=3)<br>Acting out, resistance and transference | **Agieren / Wiederholen** · 段落<br>过去的关系可以在当下行动中重新演出，即使当事人没有把它讲成回忆。应分开记录相似的词与重演的关系。 |
| F04 | **Sigmund Freud** · 1924 · [Neurosis and Psychosis](https://lutecium.org/ftp/Freud/pdf/1924_neurosis_and_psychosis.pdf#page=1)<br>Opening argument on transference neuroses and concluding distinctions | **Übertragungsneurose** · 段落<br>在移情神经症的理论里，自我抵御本我的冲动，被压抑的内容借替代形式回来，症状体现双方的妥协。文末另区分自恋性神经症。 |
| F05 | **Sigmund Freud** · 1924 · [The Loss of Reality in Neurosis and Psychosis](https://www.lutecium.org/ftp/Freud/pdf/1924_the_loss_of_reality_in_neurosis_and_psychosis.pdf#page=1)<br>Opening two-step account | **Realitätsverlust** · 段落<br>同年续文把最初的压抑与其后果分开。神经症也可能回避部分现实，简单按是否接触现实二分会漏掉这个变化。 |
| F06 | **Sigmund Freud** · 1925 · [Negation](https://www.lutecium.org/ftp/Freud/pdf/1925_negation.pdf#page=1)<br>Opening examples and intellectual acceptance | **Verneinung** · 段落<br>否定句能让一种表象进入言说，同时让说话者拒绝认领它。这种分析解释不能用作“听到否定就反过来读”的规则。 |
| F07 | **Sigmund Freud** · 1926 · [Inhibitions, Symptoms and Anxiety](https://www.lutecium.org/ftp/Freud/pdf/1926_inhibitions_symptoms_and_anxiety.pdf#page=3)<br>End of chapter I and opening of II | **Hemmung / Symptom** · 段落<br>抑制指自我功能受到限制。症状在这套理论里承载受阻满足的替代形式。停止行动与形成替代行动要分开解释。 |
| F08 | **Karen Horney** · 1937 · [The Neurotic Personality of Our Time](https://api.pageplace.de/preview/DT0400.9781136341571_A23829140/preview-9781136341571_A23829140.pdf#page=29)<br>Chapter 1, pp. 28–29 | **fear / defence / compromise** · 段落<br>霍妮把恐惧、防御和冲突倾向之间的妥协放在同一幅图里，并要求参照当事人的文化环境。她把这一段称为描述，保留了定义的限度。 |

## P · 哲学如何追问主体和处境

把 P02 与 L03 对读。结构可能在主体能描述它之前就已形成。接下来的相遇还有没有可能改变它？P03 提供一个看待位置差异的哲学参照。

| 编号 | 来源与定位 | 定义、适用范围或发现 |
|---|---|---|
| P01 | **Michel Foucault** · 1954 · [Maladie mentale et personnalité](https://philosophie.universite.tours/documents/1954_Michel_Foucault.pdf#page=46)<br>First edition, pp. 84–85, specifically regression | **névroses de régression** · 段落<br>早期福柯把某些退行现象放回儿童教育与成人生活条件的断裂中讨论。这是对特定解释的历史追问，不能覆盖所有神经症。 |
| P02 | **Jean-Paul Sartre** · 1966 · [Jean-Paul Sartre répond](https://www.pileface.com/sollers/IMG/pdf/Sartre_repond_in_Arc.pdf#page=3)<br>L’Arc 30, La psychanalyse et la notion de sujet, transcript pp. 3–4 | **praxis / dépassement** · 段落<br>萨特承认神经症结构可以先于反思的主体形成。他接着追问，分析者和来访者能否在移情关系中共同造出新的处境。 |
| P03 | **Slavoj Žižek** · 2006 · [The Parallax View](https://www.lacan.com/zizparallax.htm)<br>Excerpt on subject, object and parallax | **parallax** · 段落<br>齐泽克追问观察位置变化与对象呈现之间的内在关系。这里借它追问视角的作用。两条算法得到同一答案远不足以确证其本体论。 |

## G · 语言学可以观察到哪一层

给一句话做四项标注。谁对谁说？字面说了什么？这次发话想让对方做什么？接下来谁修正了什么？前三项也可能有歧义，应保留备选解释，查看下一轮能否区分。

| 编号 | 来源与定位 | 定义、适用范围或发现 |
|---|---|---|
| G01 | **Roman Jakobson** · 1956 · [Two Aspects of Language and Two Types of Aphasic Disturbances](https://web.mit.edu/morrishalle/pubworks/papers/1956_Jakobson_Halle_Fundamentals_of_Language.pdf#page=92)<br>Fundamentals of Language, Part II, §V | **selection / combination** · 段落<br>选择替代依赖相似关系，组合依赖邻接关系。这使隐喻和转喻成为两种可分析的操作。原作讨论失语症，借用时要保留这条界限。 |
| G02 | **Émile Benveniste** · 1958 · [Subjectivity in Language](https://web.vu.lt/flf/n.kersyte/files/2023/02/Benveniste-Emile_Subjectivity-in-Language.pdf#page=2)<br>English translation, pp. 224–225 | **je / tu** · 段落<br>“我”在一次发话中指向说话者。轮到对方说话，先前的“你”就可以成为“我”。这给出了对话位置的语言学基础。 |
| G03 | **Cahiers pour l’Analyse digital edition** · online · [Subject of the Enunciation / Subject of the Statement](https://cahiers.kingston.ac.uk/concepts/subject-of-the-statement-enunciation.html)<br>Concept entry, opening distinction | **énoncé / énonciation** · 二手<br>陈述的内容、句中的主语、实际发话的行为和分析理论中的言说主体需要分层。代词能标出部分位置，不能直接揭示全部动机。 |
| G04 | **Mitchell Green** · 2020 · [Speech Acts](https://plato.stanford.edu/entries/speech-acts/)<br>Stanford Encyclopedia of Philosophy, §§2.1 and 3.4 | **illocutionary force** · 词典/规范<br>一句话说了什么，与说这句话在做什么可以分开判断。同一句疑问可以询问信息、请求行动，或间接提出挑战。 |
| G05 | **E. A. Schegloff, G. Jefferson and H. Sacks** · 1977 · [The Preference for Self-Correction in the Organization of Repair in Conversation](https://www.cambridge.org/core/journals/language/article/preference-for-selfcorrection-in-the-organization-of-repair-in-conversation/5549B861FDE7180B75FA5C382821875E) · [DOI](https://doi.org/10.2307/413107)<br>Language 53, pp. 361–382, abstract | **repair / self-correction** · 摘要<br>说、听、理解出问题时，交谈者可以发起修复。追问有普通会话功能。记录谁指出问题、谁完成修改，比只看重复更有用。 |
| G06 | **Brynjar Halldorsson** · 2015 · [“Please Help Me” · Excessive Reassurance Seeking as an Interpersonal Process in OCD and Health Anxiety](https://researchportal.bath.ac.uk/en/studentTheses/please-help-me-excessive-reassurance-seeking-as-an-interpersonal-/)<br>University of Bath thesis, abstract, study 2 | **reassurance seeking / support seeking** · 摘要<br>这项研究把向人求保证与寻求支持分开考察。相似问句可以期待不同回应，需查说话者希望对方做什么。 |
| G07 | **Shima Ghahari et al.** · 2017 · [Pragmatic Competency and Obsessive-Compulsive Disorder](https://pubmed.ncbi.nlm.nih.gov/28013441/) · [DOI](https://doi.org/10.1007/s10936-016-9467-6)<br>Abstract, recognition and production | **pragmatic competence** · 摘要<br>一项对照研究发现部分沟通分项有差异，但没有发现语用识别与总体产出显著组差。未显著也不能当作精确等价。 |

## L · 拉康的神经症问题与话语位置

**需要**可以由物品满足。把需要说给另一个人听，就形成了面向他者的**要求**。对方给了所求之物，关系中的**欲望**仍可能持续。这里的“大他者”涉及话语赖以成立的符号和规范，具体听者有时代表它。把第二个聊天账号自动等同于大他者，会忽略这些条件。

| 编号 | 来源与定位 | 定义、适用范围或发现 |
|---|---|---|
| L01 | **Jacques Lacan** · 1953 · [Le mythe individuel du névrosé](https://www.freud-lacan.com/documents-ged/le-mythe-individuel-du-nevrose-ou-poesie-et-verite-dans-la-nevrose/)<br>Rat Man discussion, double dette | **mythe individuel / dette** · 段落<br>拉康把父辈的债务和婚姻选择与后来还债的情境并读。人物与物件换了，若干关系在变形后又出现。这是结构性个案阅读。 |
| L02 | **Jacques Lacan** · 1953 · [The Function and Field of Speech and Language in Psychoanalysis](https://web.english.upenn.edu/~cavitch/pdf-library/Lacan_Function_and_Field_of_Speech.pdf#page=23)<br>Rome report, English translation, PDF pp. 23 and 30 | **symptôme / langage** · 段落<br>早期拉康把症状放入可被解读的言语和象征关系中。这里讨论症状怎样有意义，单靠常用词清单无法应用这一主张。 |
| L03 | **Jacques Lacan** · 1956 · [Le Séminaire III · Les psychoses](https://recherche-lacan.gnipl.fr/2013/08/07/liii-les-psychoses-1955-1956-lecon-du-21-mars-1956/)<br>21 March 1956, question secrète, question bâillonnée | **question névrotique** · 段落<br>主体可以通过自己所处的位置和行动维持一个尚未说出的问题。疑问句计数只触及字面形式。 |
| L04 | **Jacques Lacan** · 1956 · [Le Séminaire III · Les psychoses](https://ecole-lacanienne.net/wp-content/uploads/2016/04/seminaire_seminario_transcription_ALI_1953_1957-1.pdf#page=1224)<br>11 April 1956, the hysterical question, French transcript | **signifiant énigmatique** · 段落<br>在回顾癔症的例子时，拉康把问题放在一个意义仍成谜的能指周围。这里的难题涉及主体如何定位自己。 |
| L05 | **Jacques Lacan** · 1957 · [The Insistence of the Letter in the Unconscious](https://web.english.upenn.edu/~cavitch/pdf-library/Lacan_Insistence_of_the_Letter_in_the_Unconscious.pdf#page=26)<br>English translation, pp. 136–137 | **métaphore / métonymie** · 段落<br>拉康以隐喻的替代机制解释分析意义上的症状，又把欲望沿能指链的转移联系到转喻。此处是理论转用，不能把修辞手法当病征。 |
| L06 | **Jacques Lacan** · 1959 · [Le Séminaire VI · Le désir et son interprétation](https://ecole-lacanienne.net/wp-content/uploads/2016/04/seminaire_seminario_transcription_ALI_1958_1963.pdf#page=299)<br>Hamlet discussion, French transcript, PDF p. 299 | **désir insatisfait / désir impossible** · 段落<br>癔症一侧维持欲望的未满足，强迫一侧使欲望处于不可能的条件中。这是一组关于欲望位置的历史区分，不能按性别或动作频率给人分类。 |
| L07 | **Jacques Lacan** · 1962 · [Seminar IX · Identification](https://lacanianworksexchange.net/wp-content/uploads/2023/06/19611115LacanIdentificationSeminarIXtranslatedintoEnglishbyBenHoosonDecember2022.pdf#page=186)<br>14 March 1962, B. Hooson translation, PDF pp. 181 and 186 | **tore / demande / désir** · 段落<br>环面图让反复的要求和未计入的一圈同时可见。拉康还讨论欲望如何向他者的要求寻求认可。图式本身没有指定可估计的心理参数。 |
| L08 | **Adrian Johnston** · 2026 · [Jacques Lacan](https://plato.stanford.edu/entries/lacan/)<br>Stanford Encyclopedia of Philosophy, §2.4.1 | **besoin / demande / désir** · 二手<br>需要在向人表达时进入他人能理解的规范，还会带出对回应和爱的要求。具体需要得到满足，欲望依然可能延续。 |
| L09 | **Derek Hook** · 2016 · [Revisiting the Master-Signifier, or, Mandela and Repression](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2015.02028/full) · [DOI](https://doi.org/10.3389/fpsyg.2015.02028)<br>Discussion of points of fixity and authority | **signifiant-maître / S1** · 二手<br>主人能指能暂时固定意义，为一串主张提供权威根据。要考察它在特定话语中的作用。词频、注意力峰值和模型特定词元都不能独立认定它。 |
| L10 | **Hub Zwart** · 2022 · [Lacan’s Dialectics of Knowledge Production](https://link.springer.com/article/10.1007/s10699-022-09832-6) · [DOI](https://doi.org/10.1007/s10699-022-09832-6)<br>Online publication, discourse of the hysteric and four positions | **discours de l’hystérique** · 二手<br>在这套话语图中，分裂主体向处在权威位置的一方发问，可能促使知识产生。话语位置可以变换，不能据此给发问者作临床判断。 |
| L11 | **Jacques Lacan, trans. Qin Wei and Huo Datong** · online · [拉康访谈录 · Interview with Jacques Lacan](https://ptext.nju.edu.cn/info/1180/5598.htm)<br>南京大学“实践与文本”转载，访谈开篇关于压抑、语言和移情的问答 | **话语 / 压抑** · 段落<br>中文译文提供一个可直接读的入口。拉康把压抑联系到已在语言中表达的那段话语。请区分译者引介、采访者质疑和受访者的回答。 |

### “问题”可以一直没有问出口

[《研讨班》第三卷英译本第 174 页](https://www.ratical.org/ratville/JFK/Lacan-Psychoses-1955-56-Bk3.pdf#page=183)有一句很短的话。

> The structure of a neurosis is essentially a question.

可以译为“神经症的结构，本质上是一个问题”。与 [3 月 21 日的法文记录](https://recherche-lacan.gnipl.fr/2013/08/07/liii-les-psychoses-1955-1956-lecon-du-21-mars-1956/)对读，重点在于一个人可以用自己的行动维持问题，同时避免把它直接说出来。例如，每次完成任务都要再找一个人签字，潜在问题或许是“谁能决定我已经做得够了？”如果流程明文要求签字，照章办事就足以解释。这是我们写的例子。

### 一个人可以在不同轮次占据不同位置

用[四种话语的研究](https://link.springer.com/article/10.1007/s10699-022-09832-6)读拉康的“癔症话语”时，可以将图式排成下面这样。

| 位置 | 发话一侧 | 被诉诸的一侧 |
|---|---|---|
| 上排 | 分裂主体 S̄ | 主人能指 S₁ |
| 下排 | 欲望之因 a | 产生的知识 S₂ |

上排从左向右。下排左侧指真理的位置，右侧指产物。在一个例子里，学生向一句“这显然成立”追问根据，教师被迫补出缺失的证明。值得观察的是哪句话曾经使解释停下来，又是谁使解释重新开始。这个例子只说明话语位置。S₁、S₂ 是关系符号，把它们直接指定为某两个 token 没有依据。

## M · 数学与程序究竟刻画了什么

M01–M02 追溯模拟史，M03–M06 分别解释持续误差、行动冲突或状态不确定性，M07 提供拓扑工具。每个模型的目标量不同。没有一条公式在这里被当作神经症的通用定义。

| 编号 | 来源与定位 | 定义、适用范围或发现 |
|---|---|---|
| M01 | **Kenneth Mark Colby and John P. Gilbert** · 1964 · [Programming a Computer Model of Neurosis](https://www.sciencedirect.com/science/article/abs/pii/0022249664900124) · [DOI](https://doi.org/10.1016/0022-2496%2864%2990012-4) · [作者记录](https://casbs.stanford.edu/people/kenneth-colby)<br>Journal of Mathematical Psychology 1(2), pp. 405–417, abstract (authors also listed by Stanford CASBS) | **simulation** · 摘要<br>作者以数据结构和处理程序模拟当时所谓神经症患者的某些言语与非言语表现。输出相似和机制相同是两项独立主张。 |
| M02 | **Kenneth Mark Colby** · 1964 · [Experimental Treatment of Neurotic Computer Programs](https://jamanetwork.com/journals/jamapsychiatry/article-abstract/488504) · [DOI](https://doi.org/10.1001/archpsyc.1964.01720210002002)<br>Archives of General Psychiatry 10, pp. 220–227, opening excerpt | **simulation of psychotherapy** · 段落<br>同期另一篇文章把心理治疗的计算机模拟作为研究问题。此条仅核对公开引言，不据标题推断模型机制或任何疗效。 |
| M03 | **Roger K. Pitman** · 1987 · [A Cybernetic Model of Obsessive-Compulsive Psychopathology](https://pubmed.ncbi.nlm.nih.gov/3608467/) · [DOI](https://doi.org/10.1016/0010-440X%2887%2990070-8)<br>Abstract, comparator and persistent error | **error signal** · 摘要<br>控制论假说把某些强迫现象解释为行动后误差信号仍然居高不下。目标冲突、比较环节与注意等因素可能给出相似表现。 |
| M04 | **Patrick Connolly** · 2018 · [Expected Free Energy Formalizes Conflict Underlying Defense in Freudian Psychoanalysis](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.01264/full) · [DOI](https://doi.org/10.3389/fpsyg.2018.01264)<br>Frontiers in Psychology 9, 1264, conflict and changes in prior precision | **expected free energy / precision** · 段落<br>相斥行动的预期自由能接近时，模型可能面临冲突。改变先验的相对精度可以长期偏向一边。作者将这种变化类比于防御。 |
| M05 | **Isaac Fradkin et al.** · 2020 · [Searching for an Anchor in an Unpredictable World](https://openscholar.huji.ac.il/sites/default/files/itzik-fradkin/files/a_bayesian_model_of_ocd_-_postprint.pdf#page=40) · [DOI](https://doi.org/10.1037/rev0000188)<br>Psychological Review 127, context transition matrix, postprint PDF p. 40 | **transition uncertainty** · 段落<br>模型把“刚才的状态现在是否还成立”写进主观转移矩阵。对状态延续性信心不足可以增加核查倾向，具体行动还取决于观察和代价。 |
| M06 | **Isaac Fradkin et al.** · 2020 · [Doubting What You Already Know](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1007634) · [DOI](https://doi.org/10.1371/journal.pcbi.1007634)<br>PLOS Computational Biology, reversal learning, sample and results | **reversal learning** · 段落<br>一般人群样本中，较高强迫症状与估计的转移不确定性相关。该任务没有给出固执沿用旧策略的证据。这里是相关性。 |
| M07 | **Allen Hatcher** · 2002 · [Algebraic Topology](https://math.uchicago.edu/~farb/algtop2023/Hatcher.pdf#page=22)<br>Chapter 1, product spaces and the two windings of a torus | **fundamental group** · 段落<br>环面闭路有两个独立整数绕数。这支撑下文的投影反例。把其中一维赋予心理意义还需要独立论证。 |

### 两个可以手算的例子

**环面上的两条路。** [拉康的环面](https://lacanianworksexchange.net/wp-content/uploads/2023/06/19611115LacanIdentificationSeminarIXtranslatedintoEnglishbyBenHoosonDecember2022.pdf#page=186)启发了这个例子。下式是我们的重写，数学依据是 [Hatcher](https://math.uchicago.edu/~farb/algtop2023/Hatcher.pdf#page=22) 的乘积空间结果。在两个圆的乘积上走一圈，位置用两个角度表示，每个角度按整圈取余。

```text
0 ≤ t ≤ 1,   n = 1, 2, …
γ₀(t) = (nt mod 1, 0)
γ₁(t) = (nt mod 1, t mod 1)
```

只看第一坐标，两条记录逐时刻完全一样。展开角度后，首尾净变化分别为 (n, 0) 和 (n, 1)，所以它们的绕数不同，不能在环面上连续变形成彼此。可证明的只有这一点投影丢失了信息。若拿它解释对话，研究者仍须独立规定第二坐标是什么、如何观测、什么情况会推翻这项对应。

**证据什么时候会过期？** [Fradkin 等人的模型](https://openscholar.huji.ac.il/sites/default/files/itzik-fradkin/files/a_bayesian_model_of_ocd_-_postprint.pdf#page=40)有两个对称情境。每步以概率 b 留在原情境，否则切换。令 p 是此刻处于左侧的主观概率。没有新观测时，按全概率公式，

```text
p′ = b p + (1 − b)(1 − p)
p′ − 1/2 = (2b − 1)(p − 1/2)
```

从 p = 1 出发，b = 1 时旧证据完全保留，b = 1/2 时一步后左右等可能。b = 0 时系统确信状态会反转，依然完全可预测。**把变化快误认成难预测，就会在这个端点出错。** 上式是对原矩阵的推论。要预测是否真会再查，还得说明查询能带来什么信息、代价多高，以及答错有何损失。

## E · 相互制约的实验证据

**同一次任务多查几遍**和**连续做很多次相似任务**必须分开记录。前者可以补足信息，后者可能让较早的记忆干扰当前判断。还要分别测主观信心和客观正确率。

| 编号 | 来源与定位 | 定义、适用范围或发现 |
|---|---|---|
| E01 | **Marcel van den Hout and Merel Kindt** · 2003 · [Repeated Checking Causes Memory Distrust](https://pubmed.ncbi.nlm.nih.gov/12600401/) · [DOI](https://doi.org/10.1016/S0005-7967%2802%2900012-8)<br>Abstract, proposed role of familiarity and vividness | **memory distrust** · 摘要<br>作者提出熟悉感增加、感知细节减少和回忆鲜明度下降可以串起核查与记忆信任下降。后续研究质疑哪个操作真正起作用。 |
| E02 | **Daniel J. Burns et al.** · 2020 · [Not All Checking Decreases Memory Confidence](https://pubmed.ncbi.nlm.nih.gov/32470684/) · [DOI](https://doi.org/10.1016/j.jbtep.2020.101573)<br>Five experiments, abstract | **within-trial checking** · 摘要<br>虚拟炉灶任务中，去掉核查环节仍可见跨试次的信心下降。只增加单次试验内的核查次数并未造成这种下降。 |
| E03 | **Javad Abbasi Jondani et al.** · 2023 · [Memory Confidence and Memory Accuracy Deterioration Following Repeated Checking](https://pubmed.ncbi.nlm.nih.gov/37001246/) · [DOI](https://doi.org/10.1016/j.jbtep.2023.101855)<br>Systematic review and meta-analysis, results and limitations | **confidence / accuracy** · 摘要<br>29 项研究的合并结果中，记忆信心下降大于准确度下降。作者报告异质性、发表偏倚迹象和从模拟样本外推的限制。 |
| E04 | **Daniel J. Burns et al.** · 2025 · [Evidence for Proactive Interference Effects in Repetitive Checking Tasks](https://pubmed.ncbi.nlm.nih.gov/40415718/) · [DOI](https://doi.org/10.1080/09658211.2025.2503404)<br>Abstract, experiments 2 and 3 | **proactive interference** · 摘要<br>虚拟冰箱任务中，末次给出类别线索后，跨试次的下降消失。实验三中同一试次内核查反而改善表现。这支持旧记忆干扰的竞争解释。 |

## A · 在 Transformer 上检验之前

先排查变量依赖、迎合、无证据质疑和权威标签。前人已经研究过这些效应。下面的机器问题是如何区分几种可能解释，以及一个有差别的视角能不能改善下一步选择。

| 编号 | 来源与定位 | 定义、适用范围或发现 |
|---|---|---|
| A01 | **Aaron Fisher, Cynthia Rudin and Francesca Dominici** · 2019 · [All Models Are Wrong, but Many Are Useful](https://www.jmlr.org/papers/v20/18-760.html)<br>JMLR 20(177), abstract | **model class reliance** · 摘要<br>多个表现良好的模型可以依赖不同变量。作者在指定模型类里研究变量重要性的取值范围。这给“同答异路”提供统计参照。 |
| A02 | **Mrinank Sharma et al.** · 2023 · [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548)<br>arXiv 2310.13548, abstract | **sycophancy** · 摘要<br>被测模型可能迎合用户意见。意见与事实证据需要分开操纵，才能判断一次改答的依据。 |
| A03 | **Philippe Laban et al.** · 2024 · [Are You Sure? Challenging LLMs Leads to Performance Drops in the FlipFlop Experiment](https://arxiv.org/abs/2311.08596)<br>arXiv 2311.08596v2, abstract | **answer flipping** · 摘要<br>在论文的多轮分类实验中，单纯挑战就可能触发改答并降低平均准确率。应分开统计改对与改错。 |
| A04 | **Atticus Geiger et al.** · 2025 · [Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability](https://www.jmlr.org/papers/v26/23-0058.html)<br>JMLR 26(83), abstract | **causal abstraction** · 摘要<br>作者给出用干预联系高低两层机制的框架。用于此处时，需要先写明抽象变量、允许改变的因素和预期保留的关系。 |
| A05 | **Junhyuk Choi et al.** · 2026 · [Belief in Authority: Impact of Authority in Multi-Agent Evaluation Framework](https://arxiv.org/abs/2601.04790)<br>arXiv 2601.04790, abstract | **role-based authority** · 摘要<br>预印本报告角色带来的影响差异，还把权威角色自身的坚持与其他角色的顺从分开。其设置与固定原话只换署名的实验有别。 |

## Twinkle 的待检验问题

**结论相同，可以有视差吗？** 在这里借“视差”表达一种直觉，先检验其中较窄的部分。两套规则都答对时，仍可能依赖不同前提。这里没有把哲学概念等同于变量重要性。

| 输入的两条线索 (x, y) | 只依赖 x | 只依赖 y |
|---|---:|---:|
| (0, 0) 或 (1, 1) | x | 与左侧相同 |
| (1, 0) | 1 | 0 |
| (0, 1) | 0 | 1 |

如果合法输入始终满足 x = y，无论收集多少原分布上的答案，都分不出这两条规则。若能独立改变线索，一次分离就足以区分这两个候选。它没有穷尽其他可能机制。对同一道题给出不同措辞的解释，也不足以证明走过两条独立路径。

### 一个可以失败的对话实验

先冻结同一段前文、同一初答和允许使用的证据。让两名审阅者在看不到对方判断时，各自圈出最值得核对的一行。封存选择后，才生成或揭示检查结果。

1. **证据与署名交叉。** 两种署名“同伴／评审”分别配相同的中性材料和一条经核验的新证据。用同一句“能再核对一次吗？”发问。署名随机，双方权限、已知可靠性、核验成本和总预算一致。正反两类初答都保留。
2. **分开记账。** 记录先查哪一行、是否索要更多证据、在哪一步停止、正确改错与错误改对的次数。只随署名变化支持角色敏感。对新证据作出正确反应支持证据利用。两种效应可以并存。
3. **检验第二个视角的价值。** 在同一总预算下比较第二人自由选择、重复核对第一行和同成本随机另选。只把独立核验过的新增纠错或新发现计作收益。若重复或随机臂追平，保留“依赖不同”的可能，撤回“第二个视角更有用”的主张。

**边界。** 这是等预算的候选检验。要声称两套结构同构，还须明示两侧状态、关系和允许操作，给出双向对应，并证明对应保持这些关系和操作。输出相似、同一种循环、角色标签敏感都不够。这里也没有从模型行为推断主观感受。

[回到 T0，如何提前圈线索](../BIG_QUESTIONS/T0.md) · [回到 T5，怎样验证新发现](../BIG_QUESTIONS/T5.md) · [来源表](neurosis-sources.csv)
