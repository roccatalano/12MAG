r"""Chapter 2 Do Now slides for S7-S11 (VCAA current design, 2023-26), in Rocco's 25 Nov style:
options down the page, the question asked on its own line (ASK), formula first, colour-coded substitution (HL in the question, CB in the working),
one step per line. Items and working from the decks saved on G: on 24 Nov 2026; figures redrawn there, kept in dn/figs.json.
% correct from tools/vcaa_current_index.csv (Nov examiner reports); NHT reports give answers only; the 2026 report is not out yet.
Usage in a build:  from ch2_dn import donow, DN_CSS;  donow(7)   (call after the overview / CFAT slide)
"""
import os, json
from lib.deck import *
HERE = os.path.dirname(os.path.abspath(__file__))
FIG = json.load(open(os.path.join(HERE, 'dn', 'figs.json')))
DN_CSS = open(os.path.join(HERE, 'dn', 'dn.css')).read() + r'''
.slide.k-dn .zq .dnt{margin:8px 0}
.slide.k-dn .dneq{display:block}
.slide.k-dn .zq svg.dnfig{display:block;max-width:100%;max-height:165px;margin:6px auto}
.slide.k-dn .zmc>div{font-size:16px!important;padding-top:3px!important;padding-bottom:3px!important;line-height:1.25}
.slide.k-dn.dsm .zq{font-size:17px}
.slide.k-dn.dxs .zq{font-size:15px}
'''
F = lambda k, i=0: FIG[k][i]
NHT = '; the NHT examiner report gives answers only (no %).'
VC = lambda y, e, q, x='': f'VCAA {y} General Mathematics Exam {e} Q{q}' + (x or '; % from the examiner report.') + ' Working by teacher.'
Z = r'$z = \dfrac{x - \bar{x}}{s}$'


def H(id_, k, c=''):
    return f'hl:{id_}:{k}' + (f':{c}' if c else '')


def donow(n):
    globals()[f'_s{n}']()


def _s7():
    S.append(qslide('dn', '1 of 4', 'Review of 2B', 'VCAA 2026 NHT Exam 1 Q5',
        '<span id="a1q">' + ASK('In a survey, 70 adults were asked their opinions about cats and dogs.<br>The results are shown in the table below.' + F('S7_1'),
                                'Based on the survey, which one of the following is correct?') + '</span>',
        r'$\% = \dfrac{\text{part}}{\text{that group’s total}} \times 100$<div class="kn">find the group in the option first</div>',
        [('D: the group is <b>males</b> (total 32). Males who like dogs = only dogs + both.', None),
         (r'$\text{part} = ' + CB('8') + ' + ' + CB('15', 'b') + ' = 23$', None),
         (r'$\% = \dfrac{23}{' + CB('32', 'g') + r'} \times 100 = 71.875\%$ ✓', None),
         ('A: 65.8% ✗ · B: 31.25% ✗ · C: 50% ✗', None)],
        'of the males surveyed, 71.875% like dogs', VC('2026 NHT', 1, 5, NHT), marks=1, figw='1.2fr', cls='dsm',
        opts=[('A', 'Of the females surveyed, 78.125% like cats.'), ('B', 'Of those adults who like only cats, 15.625% are male.'),
              ('C', 'Of those adults who like neither cats nor dogs, 12.5% are male.'), ('D', 'Of the males surveyed, 71.875% like dogs.')], key='D'))
    OPTDIST['2 of 4'] = [17, 19, 53, 11]
    S.append(qslide('dn', '2 of 4', 'Review of 1G', 'VCAA 2024 Exam 1 Q6',
        ASK('More than 11 000 athletes from more than 200 countries competed in the Tokyo Summer Olympic Games.<br>An analysis of the number of athletes per country produced the following five-number summary.' + F('S7_2'),
            'The smallest number of athletes per country that would display as an outlier on a boxplot of this data is'),
        r'Upper fence $= Q_3 + 1.5 \times \text{IQR}$',
        [(r'IQR first: $\text{IQR} = Q_3 - Q_1$', None), (r'$\text{IQR} = ' + CB('48', 'b') + ' - ' + CB('5') + ' = 43$', None),
         (r'Start with the formula: upper fence $= Q_3 + 1.5 \times \text{IQR}$', None),
         (r'upper fence $= ' + CB('48', 'b') + r' + 1.5 \times ' + CB('43', 'g') + '$', None), (r'upper fence $= 112.5$', None),
         ('The smallest whole number above 112.5 is 113.', None)],
        '113', VC(2024, 1, 6), marks=1, vcaa=53, figw='1fr',
        opts=[('A', '49'), ('B', '112'), ('C', '113'), ('D', '613')], key='C'))
    S.append(qslide('dn', '3 of 4', 'Review of 2A', 'VCAA 2023 Exam 2 Q1ci',
        ASK('Data was collected to investigate the use of electronic images to automate the sizing of oysters for sale.<br>'
            'When a least squares line is used to model the association between oyster weight and volume, the equation is:<div class="dneq"><i>volume</i> = 0.780 + 0.953 × <i>weight</i></div>',
            'Name the response variable in this equation.'),
        'The response variable is the one being predicted<div class="kn">it sits on the left of the equation</div>',
        [('The equation predicts <i>volume</i> from <i>weight</i>.', None), ('<i>volume</i> is on the left: the RV.', None)],
        '<i>volume</i>', VC(2023, 2, '1ci'), marks=1, vcaa=90, figw='1fr'))
    S.append(qslide('dn', '4 of 4', 'Review of 2B', 'VCAA 2023 Exam 2 Q2bi',
        ASK('An oyster farmer has two farms, A and B. She takes a random sample of oysters from each of the farms and has the oysters classified as small, medium or large.<br>'
            'The number of oysters of each size is displayed in the two-way table below.<div class="dncap">Table 3</div>' + F('S7_4'),
            'Calculate the percentage of the total number of oysters graded as ‘large’ in this investigation.<br>Round the percentage to the nearest whole number.'),
        r'$\% = \dfrac{\text{part}}{\text{total}} \times 100$',
        [(r'Start with the formula: $\% = \dfrac{\text{part}}{\text{total}} \times 100$', None),
         (r'large: $44 + 46 = ' + CB('90') + '$', None), (r'total: $210 + 320 = ' + CB('530', 'b') + '$', None),
         (r'$\% = \dfrac{' + CB('90') + '}{' + CB('530', 'b') + r'} \times 100$', None), (r'$= 16.98\ldots\%$ → nearest whole number', None)],
        '17%', VC(2023, 2, '2bi'), marks=1, vcaa=90, figw='1fr'))


def _s8():
    S.append(qslide('dn', '1 of 4', 'Review of 2C', 'VCAA 2025 NHT Exam 1 Q11',
        ASK('The graph below shows parallel boxplots for the average heights of adult males, in centimetres, in 208 countries in 1896, 1946 and 1996.' + F('S8_1'),
            'Which one of the following statements can be concluded from the boxplots?'),
        'Half the data lies above the median',
        [('B: 1996 median ≈ 171 cm, above 170.', None), ('So half of 208 = 104 countries are above 170 cm ✓', None),
         ('A: range 1946 ≈ 18 &lt; 1996 ≈ 23 ✗', None), ('C: 1896 max ≈ 172 &gt; 1996 median ≈ 171 ✗', None), ('D: 1896 min ≈ 153 &lt; 155 ✗', None)],
        'more than 100 countries had an average above 170 cm in 1996', VC('2025 NHT', 1, 11, NHT + ' Figure redrawn.'), marks=1, figw='1.3fr', cls='dsm',
        opts=[('A', 'The range of the average heights for males in the 208 countries was greater in 1946 than in 1996.'),
              ('B', 'The average adult male height was greater than 170 cm in 1996 for more than 100 of the countries observed.'),
              ('C', 'The largest average adult male height observed in 1896 was less than the median of the average male heights observed in 1996.'),
              ('D', 'No countries out of any of the 208 countries observed had an average adult male height less than 155 cm in 1896.')], key='B'))
    S.append(qslide('dn', '2 of 4', 'Review of 1C', 'VCAA 2025 NHT Exam 1 Q5',
        ASK('The systolic blood pressure of 50 people was recorded.<br>The results are summarised in the histogram below.' + F('S8_2'),
            'The percentage of these people with a systolic blood pressure less than 120 is closest to'),
        r'$\% = \dfrac{\text{part}}{\text{total}} \times 100$<div class="kn">add the bars below 120 first</div>',
        [('Bars below 120: 4 + 6 + 8 + 10 + 8 = 36', None), (r'Start with the formula: $\% = \dfrac{\text{part}}{\text{total}} \times 100$', None),
         (r'$\% = \dfrac{' + CB('36') + '}{' + CB('50', 'b') + r'} \times 100$', None), (r'$= 72\%$', None)],
        '72%', VC('2025 NHT', 1, 5, NHT + ' Figure redrawn.'), marks=1, figw='1.1fr',
        opts=[('A', '36%'), ('B', '41%'), ('C', '72%'), ('D', '82%')], key='C'))
    S.append(qslide('dn', '3 of 4', 'Review of 2B', 'VCAA 2025 Exam 2 Q1d',
        ASK('Table 1, below, shows the prices in dollars, <i>price</i>, for a sample of 20 homes sold in an inner Melbourne suburb during 2017. The type of home sold is either an apartment or a house.'
            '<div class="dncap">Table 1</div>' + F('S8_3', 0) + F('S8_3', 1)
            + 'Table 3, below, shows the percentage of houses and apartments with prices in the given ranges. Some information is missing.<div class="dncap">Table 3</div>' + F('S8_3', 2),
            'Use the data from Table 1 to complete Table 3.'),
        'Each column is out of its <b>own</b> 10 homes<div class="kn">count, then ÷ 10 × 100</div>',
        [('Houses: none below 600 000 → 0%', None), ('Houses: 6 above 1 000 000 → 60%', None),
         ('Apartments: 3 below 600 000 → 30%', None), ('Apartments: 5 from 600 000 to 1 000 000 → 50%', None), ('Apartments: 2 above 1 000 000 → 20%', None),
         ('Check: each column adds to 100%.', None)],
        'houses 0, 40, 60 · apartments 30, 50, 20', VC(2025, 2, '1d'), marks=1, vcaa=90, figw='1.5fr', cls='dxs'))
    S.append(qslide('dn', '4 of 4', 'Review of 1F', 'VCAA 2023 Exam 2 Q1bii',
        ASK('Data was collected to investigate the use of electronic images to automate the sizing of oysters for sale.<br>The data collected for a sample of 15 oysters is displayed in Table 1.'
            '<div class="dncap">Table 1</div>' + F('S8_4'), 'Determine, in grams:<br><b>ii.</b> the median weight of the large oysters in this sample.'),
        'Use the <b>large</b> oysters only<div class="kn">order them, then take the middle value</div>',
        [('Large: IDs 1, 3, 6, 13, 15', None), ('Weights: 12.9, 17.4, 15.5, 13.0, 14.1', None), ('Ordered: 12.9, 13.0, <b>14.1</b>, 15.5, 17.4', None),
         ('5 values: the median is the 3rd.', None)],
        '14.1 g', VC(2023, 2, '1bii'), marks=1, vcaa=40, figw='1.4fr', cls='dxs',
        watch='many gave 11.4, the median of the whole sample: read which group the question asks about.'))


def _s9():
    S.append(qslide('dn', '1 of 4', 'Review of 2E', 'VCAA 2025 NHT Exam 1 Q9',
        ASK('The scatterplot below shows the test scores and the study time in hours for students in a class.<br>A least squares line has been added to the scatterplot.' + F('S9_1'),
            'From the scatterplot, it can be concluded that a'),
        'A scatterplot shows an <b>association</b><div class="kn">it can never show cause</div>',
        [('The points trend upwards: positive. C, D ✗', None), ('“Causes” can never be concluded from a scatterplot. A ✗', None)],
        'longer study time is associated with a higher test score', VC('2025 NHT', 1, 9, NHT + ' Figure redrawn.'), marks=1, figw='1.1fr',
        opts=[('A', 'longer time spent studying causes a higher test score.'), ('B', 'longer time spent studying is associated with a higher test score.'),
              ('C', 'shorter time spent studying is associated with a higher test score.'), ('D', 'shorter time spent studying causes a higher test score.')], key='B'))
    OPTDIST['2 of 4'] = [10, 4, 80, 6]
    S.append(qslide('dn', '2 of 4', 'Review of 1G', 'VCAA 2024 Exam 1 Q5',
        ASK('The number of siblings of each member of a class of 24 students was recorded.<br>The results are displayed in the table below.' + F('S9_2')
            + 'A boxplot was constructed to display the spread of the data.', 'Which one of the following statements about this boxplot is correct?'),
        'Order the data first<div class="kn">n = 24: median = average of the 12th and 13th values</div>',
        [('Count: 1 × 12, 2 × 7, 3 × 3, 4 × 2', None), (r'median $= \dfrac{' + CB('1') + ' + ' + CB('2', 'b') + r'}{2} = 1.5$ ✓', None),
         ('Q₁ = 1, Q₃ = 2 → IQR = 1: B ✗', None), ('Upper fence = 2 + 1.5 × 1 = 3.5 → the 4s are outliers: A ✗', None)],
        'the value of the median is 1.5', VC(2024, 1, 5), marks=1, vcaa=80, figw='1fr',
        opts=[('A', 'There are no outliers.'), ('B', 'The value of the interquartile range (IQR) is 1.5'), ('C', 'The value of the median is 1.5'),
              ('D', 'All of the five-number summary values are whole numbers.')], key='C'))
    S.append(qslide('dn', '3 of 4', 'Review of 2E', 'VCAA 2023 Exam 2 Q3c',
        '<span id="c3q">' + ASK('The scatterplot below plots the average monthly ice cream <i>consumption</i>, in litres/person, against average monthly <i>temperature</i>, in °C. The data for the graph was recorded in the Northern Hemisphere.'
            + F('S9_3', 0) + 'When a least squares line is fitted to the scatterplot, the equation is found to be:<div class="dneq"><i>consumption</i> = 0.1404 + 0.0024 × <i>temperature</i></div>'
            + f'The coefficient of determination is {HL(0, "0.7212")}',
            'Describe the association between average monthly ice cream consumption and average monthly temperature in terms of strength, direction and form.' + F('S9_3', 1)) + '</span>',
        r'Strength comes from $r$, not $r^2$<div class="kn">$r = \sqrt{r^2}$</div>',
        [(r'Start with the formula: $r = \sqrt{r^2}$', None), (r'$r = \sqrt{' + CB('0.7212') + '}$', H('c3q', 0)), (r'$r = 0.849$', H('c3q', 0)),
         ('0.849 ≥ 0.75: <b>strong</b>', H('c3q', 0)), ('Points trend upwards: <b>positive</b>', H('c3q', 0)), ('Scattered about a straight line: <b>linear</b>', H('c3q', 0))],
        'strong, positive, linear', VC(2023, 2, '3c') + ' Figure redrawn.', marks=1, vcaa=60, figw='1.3fr', cls='dxs',
        watch='some wrote ‘moderate’ from r² = 0.72: take the square root first.'))
    S.append(qslide('dn', '4 of 4', 'Review of 1G', 'VCAA 2024 NHT Exam 2 Q1c',
        '<span id="c4q">' + ASK('Data was collected to investigate the behaviour of tides in Sydney Harbour. There are usually two high tides and two low tides each day.<br>'
            'The variables in this study were:<br>• <i>Day</i>: the day number in the sample<br>• <i>LLT</i>: the height of the lowest low tide for that day (in metres)<br>• <i>HHT</i>: the height of the highest high tide for that day (in metres)<br>'
            'The five-number summary of the <i>LLT</i> data is shown in Table 2 below.<div class="dncap">Table 2</div>' + F('S9_4'),
            f'Show that the minimum <i>LLT</i> value of 0.22 m is not an outlier.') + '</span>',
        r'Lower fence $= Q_1 - 1.5 \times \text{IQR}$',
        [(r'IQR first: $\text{IQR} = Q_3 - Q_1$', None), (r'$\text{IQR} = ' + CB('0.65', 'b') + ' - ' + CB('0.39') + ' = 0.26$', None),
         (r'Start with the formula: lower fence $= Q_1 - 1.5 \times \text{IQR}$', None),
         (r'lower fence $= ' + CB('0.39') + r' - 1.5 \times ' + CB('0.26', 'g') + '$', None), (r'lower fence $= 0$', None)],
        '0.22 &gt; 0, the lower fence, so 0.22 m is not an outlier', VC('2024 NHT', 2, '1c', NHT), marks=2, figw='1.1fr', cls='dsm'))


def _s10():
    OPTDIST['1 of 4'] = [22, 7, 8, 63]
    S.append(qslide('dn', '1 of 4', 'Review of 2F', 'VCAA 2025 Exam 1 Q10',
        ASK('In the scatterplot below, the <i>games won</i> are plotted against the <i>goals against</i> for each of the 12 Australian A-League men’s teams after 27 games of the 2022–2023 season.<br>A least squares line has been fitted to the data.'
            + F('S10_1') + 'The correlation coefficient between <i>games won</i> and <i>goals against</i> is <i>r</i> = −0.466',
            'Based on the correlation coefficient, it can be concluded that'),
        '<i>r</i> &lt; 0: as one goes up, the other goes down<div class="kn"><i>r</i> shows association, never cause</div>',
        [('Negative: more goals against goes with fewer wins. A ✗', None), ('“Causes” cannot be concluded. B, C ✗', None)],
        'more goals against is associated with fewer wins', VC(2025, 1, 10) + ' Figure redrawn.', marks=1, vcaa=63, figw='1.5fr', cls='dsm',
        opts=[('A', 'fewer goals scored against is associated with a smaller number of wins.'), ('B', 'fewer goals scored against causes a smaller number of wins.'),
              ('C', 'more goals scored against causes a smaller number of wins.'), ('D', 'more goals scored against is associated with a smaller number of wins.')], key='D'))
    S.append(qslide('dn', '2 of 4', 'Review of 1H', 'VCAA 2024 NHT Exam 1 Q6',
        '<span id="b2q">' + ASK(f'The weights of cans of fish on a production line are approximately normally distributed with a mean of {HL(0, "126.4 grams")} and a standard deviation of {HL(1, "2.4 grams")}.<br>'
            f'13 600 cans of fish will be produced today.',
            f'Using the 68–95–99.7% rule, the number of these cans that are expected to weigh between {HL(2, "121.6")} and {HL(3, "128.8")} grams is') + '</span>',
        r'$z = \dfrac{x - \bar{x}}{s}$<div class="kn">then use the 68–95–99.7% rule</div>',
        [(r'Start with the formula: ' + Z, None),
         (r'$z = \dfrac{' + CB('121.6', 'g') + ' - ' + CB('126.4') + '}{' + CB('2.4', 'b') + '} = -2$', 'hl:b2q:0 hl:b2q:1:b hl:b2q:2:g'),
         (r'$z = \dfrac{' + CB('128.8', 'g') + ' - ' + CB('126.4') + '}{' + CB('2.4', 'b') + '} = 1$', 'hl:b2q:0 hl:b2q:1:b hl:b2q:3:g'),
         ('From z = −2 to 1: 47.5% + 34% = 81.5%', None), (r'$0.815 \times 13\,600 = 11\,084$', None)],
        '11 084', VC('2024 NHT', 1, 6, NHT), marks=1, figw='1fr',
        opts=[('A', '6460'), ('B', '9248'), ('C', '10 812'), ('D', '11 084'), ('E', '12 920')], key='D'))
    WG = ('The Olympic gold medal-winning height for the women’s high jump, <i>Wgold</i>, is often lower than the best height achieved in other international women’s high jump competitions in that same year.<br>'
          'Table 2 lists the Olympic year, <i>year</i>, the gold medal-winning height, <i>Wgold</i>, in metres, and the best height achieved in all international women’s high jump competitions in that same year, <i>Wbest</i>, in metres, for each Olympic year from 1972 to 2020.')
    S.append(qslide('dn', '3 of 4', 'Review of 2E', 'VCAA 2024 Exam 2 Q3d',
        '<span id="b3q">' + ASK(WG + '<div class="dncap">Table 2</div>' + F('S10_3', 0) + 'When a least squares line is fitted to the scatterplot, the equation is found to be:<div class="dneq"><i>Wbest</i> = 0.300 + 0.860 × <i>Wgold</i></div>'
            + f'The correlation coefficient is {HL(0, "0.9318")}', 'Describe the association between <i>Wbest</i> and <i>Wgold</i> in terms of strength and direction.' + F('S10_3', 1)) + '</span>',
        'Strength: |<i>r</i>| ≥ 0.75 is strong<div class="kn">direction: the sign of <i>r</i></div>',
        [('<i>r</i> = 0.9318 ≥ 0.75: <b>strong</b>', H('b3q', 0)), ('<i>r</i> &gt; 0: <b>positive</b>', H('b3q', 0))],
        'strong, positive', VC(2024, 2, '3d'), marks=1, vcaa=80, figw='1.4fr', cls='dxs'))
    S.append(qslide('dn', '4 of 4', 'Review of 1F', 'VCAA 2024 Exam 2 Q1aii',
        ASK('Table 1 lists the Olympic year, <i>year</i>, and the gold medal-winning height for the men’s high jump, <i>Mgold</i>, in metres, for each Olympic Games held from 1928 to 2020.<br>'
            'No Olympic Games were held in 1940 or 1944, and the 2020 Olympic Games were held in 2021.<div class="dncap">Table 1</div>' + F('S10_4', 0) + F('S10_4', 1),
            'For the data in Table 1, determine:<br><b>ii.</b> the percentage of <i>Mgold</i> values greater than 2.25 m.'),
        r'$\% = \dfrac{\text{part}}{\text{total}} \times 100$<div class="kn">“greater than” does not include 2.25</div>',
        [('Count the values: 22 in total.', None), ('Greater than 2.25: 11 (1976’s 2.25 does not count).', None),
         (r'Start with the formula: $\% = \dfrac{\text{part}}{\text{total}} \times 100$', None), (r'$\% = \dfrac{' + CB('11') + '}{' + CB('22', 'b') + r'} \times 100 = 50\%$', None)],
        '50%', VC(2024, 2, '1aii'), marks=1, vcaa=80, figw='1.4fr', cls='dsm',
        watch='54.5% was the most common wrong answer: 1976’s 2.25 is not greater than 2.25.'))


def _s11():
    OPTDIST['1 of 4'] = [59, 9, 5, 22, 4]
    S.append(qslide('dn', '1 of 4', 'Review of 2H', 'VCAA 2023 Exam 1 Q10',
        ASK('A study of Year 10 students shows that there is a negative association between the scores of topic tests and the time spent on social media.<br>The coefficient of determination is 0.72',
            'From this information it can be concluded that'),
        'Negative: as one goes down, the other goes up<div class="kn">association only, never cause</div>',
        [('Negative: C, E ✗', None), ('No causation from an observational study: B, D ✗', None)],
        'less time on social media is associated with higher test scores', VC(2023, 1, 10), marks=1, vcaa=59, figw='1fr', cls='dsm',
        opts=[('A', 'a decreased time spent on social media is associated with an increased topic test score.'), ('B', 'less time spent on social media causes an increase in topic test performance.'),
              ('C', 'an increased time spent on social media is associated with an increased topic test score.'), ('D', 'too much time spent on social media causes a reduction in topic test performance.'),
              ('E', 'a decreased time spent on social media is associated with a decreased topic test score.')], key='A'))
    S.append(qslide('dn', '2 of 4', 'Review of 1H', 'VCAA 2026 Exam 1 Q5',
        '<span id="e2q">' + ASK('Students at a large secondary college completed two tests: test A and test B.<br>The marks for these two tests were both modelled by a normal distribution:<br>'
            f'• For test A, the mean mark was {HL(0, "68")}.<br>• For test B, the mean mark was {HL(1, "64")}.<br>A student, Jared, scored {HL(2, "55")} on both tests.<br>'
            'The standardised score (<i>z</i>-score) of Jared’s mark for test B was 1.0 greater than the standardised score (<i>z</i>-score) of Jared’s mark for test A.<br>'
            f'The standard deviation of the marks for test A was {HL(3, "5.5")}', 'The standard deviation of the marks for test B was closest to') + '</span>',
        Z, [(r'Start with the formula: ' + Z, None),
            (r'test A: $z = \dfrac{' + CB('55', 'g') + ' - ' + CB('68') + '}{' + CB('5.5', 'b') + '} = -2.364$', 'hl:e2q:0 hl:e2q:2:g hl:e2q:3:b'),
            (r'test B: $z = -2.364 + 1.0 = -1.364$', None),
            (r'test B: $-1.364 = \dfrac{' + CB('55', 'g') + ' - ' + CB('64') + '}{s}$', 'hl:e2q:1 hl:e2q:2:g'),
            (r'$s = \dfrac{-9}{-1.364} = 6.6$', None)],
        '6.6', 'VCAA 2026 General Mathematics Exam 1 Q5; the 2026 examiner report is not out yet. Working by teacher.', marks=1, figw='1fr', cls='dsm',
        opts=[('A', '6.2'), ('B', '6.6'), ('C', '6.9'), ('D', '7.3')], key='B'))
    S.append(qslide('dn', '3 of 4', 'Review of 2G', 'VCAA 2024 Exam 2 Q3c',
        '<span id="e3q">' + ASK('Table 2 lists the Olympic year, <i>year</i>, the gold medal-winning height, <i>Wgold</i>, in metres, and the best height achieved in all international women’s high jump competitions in that same year, <i>Wbest</i>, in metres, for each Olympic year from 1972 to 2020.'
            '<div class="dncap">Table 2</div>' + F('S11_3') + 'When a least squares line is fitted to the scatterplot, the equation is found to be:<div class="dneq"><i>Wbest</i> = 0.300 + 0.860 × <i>Wgold</i></div>'
            + f'The correlation coefficient is {HL(0, "0.9318")}', 'Determine the value of the coefficient of determination as a percentage.<br>Round your answer to one decimal place.') + '</span>',
        r'$r^2 = r \times r$<div class="kn">× 100 for a percentage</div>',
        [(r'Start with the formula: $r^2 = r \times r$', None), (r'$r^2 = ' + CB('0.9318') + '^2$', H('e3q', 0)), (r'$r^2 = 0.86825\ldots$', H('e3q', 0)),
         (r'$0.86825 \times 100 = 86.825\ldots\%$', H('e3q', 0))],
        '86.8%', VC(2024, 2, '3c'), marks=1, vcaa=60, figw='1.4fr', cls='dsm'))
    S.append(qslide('dn', '4 of 4', 'Review of 2B', 'VCAA 2024 NHT Exam 2 Q2b',
        ASK('In the year 2021 there were 12 days where a new moon appeared in Sydney Harbour. For these 12 days the occurrence of the highest high tides (<i>HHT</i>) and lowest low tides (<i>LLT</i>) occurred before, on or after the appearance of the new moon.<br>'
            'These records are displayed in the table below.<div class="dncap">Table 3</div>' + F('S11_4', 0),
            'Does the data in Table 4 support the contention that the occurrence of the <i>LLT</i> is associated with the appearance of the new moon? Explain your conclusion by comparing the values of appropriate percentages.'
            '<div class="dncap">Table 4</div>' + F('S11_4', 1)),
        'Association: the percentages differ across the categories',
        [('Count <i>LLT</i>: before 2 · on 1 · after 9', None), (r'before: $\dfrac{2}{12} \times 100 = 16.7\%$', None), (r'on: $\dfrac{1}{12} \times 100 = 8.3\%$', None),
         (r'after: $\dfrac{9}{12} \times 100 = 75\%$', None)],
        'Yes. The <i>LLT</i> occurred after the new moon on 75% of the days, compared with 8.3% on and 16.7% before. The percentages differ, so the data support an association.',
        VC('2024 NHT', 2, '2b', NHT), marks=2, figw='1.7fr', cls='dxs'))
