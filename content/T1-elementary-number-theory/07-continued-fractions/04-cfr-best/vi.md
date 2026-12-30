---
title: Chiếc bánh răng tốt nhất trong hộp
form: 2
quote: "Răng tôi đủ ba mươi chiếc, chiếc nào cũng là răng thật. Còn đòi gì hơn ở một cái bánh nữa?"
by: "Chiếc bánh nằm trên cùng"
---

Trong hộp, mỗi chiếc bánh răng đều nghĩ rất tốt về mình. Hộp để mở nắp trên bàn thợ, bên trong đủ các cỡ, bánh bốn răng nằm cạnh bánh trăm răng. Trên cùng là một chiếc mới tinh, ba mươi răng, sáng loáng. Oliver tự tay cắt chiếc ấy, mất đúng ba ngày.

Giáo sư Abel vừa lên tới làng, tay ôm chiếc đồng hồ lịch bằng đồng nặng trịch, thứ đồng hồ chỉ ngày trong năm và thỉnh thoảng cũng chỉ đúng. Một năm dài khoảng $365{,}2422$ ngày. Đồng hồ đếm đủ $365$ ngày là sang năm mới, nên mỗi năm hụt mất $0{,}2422$ ngày. Muốn bù lại, người ta lắp thêm một bánh nhuận. Bánh nhuận $4$ răng quay một vòng hết bốn năm, và trên một chiếc răng có gắn một cái chốt, chốt ấy cộng thêm một ngày. Bánh nhiều răng hơn thì gắn được nhiều chốt hơn. "Tôi biết trước sau gì đồng hồ cũng sai," Giáo sư nói. "Tôi chỉ mong nó sai càng muộn càng tốt."

Oliver đưa ngay chiếc bánh ba mươi răng. Nhiều răng thì làm việc tinh hơn, mà ba mươi thì nhiều hơn bốn. Có đúng thế không? Và làm sao tìm được chiếc bánh tốt nhất mà không phải thử cả hộp?

## Một vòng trọn

Muốn chấm điểm một chiếc bánh, hãy đợi bánh quay hết một vòng, vì sau đó mọi việc chỉ lặp lại. Lấy chiếc bánh $q$ răng. Quay hết một vòng là $q$ năm trôi qua, và đồng hồ hụt $q\cdot0{,}2422$ ngày. Số chốt phải là số nguyên, nên ta lấy số nguyên $p$ gần nhất. Phần chênh $q\cdot0{,}2422-p$ là sai số sau một vòng. Sai số dương nghĩa là bánh bù còn thiếu. Sai số âm nghĩa là bù quá tay.

Với bốn răng: $4\cdot0{,}2422=0{,}9688$, gắn một chốt thì sai số là $-0{,}0312$, tức $45$ phút trong bốn năm. Với ba mươi răng: $30\cdot0{,}2422=7{,}266$, gắn bảy chốt thì sai số là $0{,}266$, tức hơn sáu tiếng đồng hồ.

![Hình 1. Ba chiếc bánh nhuận. Mỗi chốt màu cam cộng thêm một ngày cho đồng hồ.](figs/01-vi.svg)

| Số răng $q$ | Số chốt $p$ | Sai số sau một vòng, tính bằng ngày |
|---:|---:|---:|
| $1$ | $0$ | $+0{,}2422$ |
| $4$ | $1$ | $-0{,}0312$ |
| $29$ | $7$ | $+0{,}0238$ |
| $30$ | $7$ | $+0{,}2660$ |
| $33$ | $8$ | $-0{,}0074$ |
| $128$ | $31$ | $+0{,}0016$ |

Bánh nhỏ về tới nơi sai $45$ phút, bánh to của Oliver về tới nơi sai hơn sáu tiếng. Dù có chia đều cái sai ấy ra từng năm, bánh ba mươi răng vẫn thua bánh bốn răng. Oliver bảo dù sao bánh của cậu vẫn bóng nhất.

Sau đó Alice thử hết các bánh từ $1$ đến $128$ răng và lập một danh sách kỷ lục. Chiếc bánh nào sau một vòng sai ít hơn tất cả những bánh ít răng hơn thì được ghi tên. Chỉ có năm chiếc được ghi: $1$, $4$, $29$, $33$ và $128$. Còn lại hơn một trăm chiếc trong hộp, chiếc nào cũng thua một chiếc nhỏ hơn mình.

![Hình 2. Sai số sau một vòng của mọi chiếc bánh cho tới 40 răng. Các bánh màu cam giữ kỷ lục, bánh của Oliver màu xám.](figs/02-vi.svg)

## Ai giữ kỷ lục?

Bác Urradom chẳng thử chiếc nào. Bác đo số $0{,}2422$ theo cách quen thuộc, lấy phần nguyên, giữ phần dư, đem $1$ chia cho phần dư, rồi viết ra ngọn tháp $0{,}2422=[0;4,7,1,3,\dots]$. Các giản phân, tức là các phân số của những tầng trên, là

$$\frac01,\quad\frac14,\quad\frac7{29},\quad\frac8{33},\quad\frac{31}{128}.$$

Đúng năm chiếc giữ kỷ lục, không sót chiếc nào. Vậy là chỉ cần hai phút để tìm ra những chiếc bánh tốt nhất, còn bao nhiêu cứ để yên trong hộp. Nhưng sao ngọn tháp lại biết ai thắng? Biết đâu ở đâu đó vẫn có một chiếc bánh khôn ngoan, không thuộc tháp nào mà lại giỏi hơn?

## Bánh ngoài tháp là bánh pha

Hãy xem chiếc bánh $25$ răng. Số chốt hợp nhất với nó là $6$. Nó không giữ kỷ lục, nhưng đứng giữa hai chiếc giữ kỷ lục là $4$ và $29$, và được pha từ chính hai chiếc ấy: $25=29-4$ răng, $6=7-1$ chốt. Nói cách khác, một vòng của bánh $25$ là một vòng của bánh $29$ bớt đi một vòng của bánh $4$. Sai số vì thế cũng trừ cho nhau:

$$0{,}0238-(-0{,}0312)=0{,}0238+0{,}0312=0{,}055.$$

Bánh $29$ sai về một phía, bánh $4$ sai về phía kia. Bớt đi cái sai ở phía kia thì càng lệch thêm về phía này. Chẳng có gì bù cho gì cả.

![Hình 3. Bớt một bước sang trái thì cũng như đi thêm một bước sang phải.](figs/03-vi.svg)

Bánh của Oliver cũng là bánh pha, chỉ có điều pha liều hơn. Nó có $9\cdot29-7\cdot33=30$ răng và $9\cdot7-7\cdot8=7$ chốt. Vì vậy nó mang chín lần sai số của bánh $29$, cộng thêm bảy lần sai số của bánh $33$, tất cả về cùng một phía: $0{,}2142+0{,}0518=0{,}266$.

Bây giờ nói cho mọi chiếc bánh. Lấy hai giản phân cạnh nhau trong tháp, và một chiếc bánh bất kỳ ít răng hơn chiếc lớn trong hai chiếc ấy. Chỉ cần ba bước.

*Pha được bằng số nguyên.* Ta tìm hai số $u$ và $v$ sao cho $u$ lần chiếc thứ nhất cộng $v$ lần chiếc thứ hai ra đúng chiếc bánh của ta, cả về răng lẫn về chốt. Đó là hai phương trình với hai ẩn. Giải ra thì phải chia cho hiệu nhân chéo của hai chiếc, mà với hai giản phân cạnh nhau, hiệu ấy luôn là $1$ hoặc $-1$. Vì vậy không có phân số nào sinh ra. (Với bánh của Oliver: $u=30\cdot8-7\cdot33=9$ và $v=7\cdot29-30\cdot7=-7$.)

*Một số dương, một số âm.* Nếu không số nào âm và $v$ ít nhất là $1$ thì chiếc bánh có ít nhất ngần ấy răng như chiếc lớn, mà ta đã nói là nó ít răng hơn. Nếu $v$ bằng $0$ thì đó là chính chiếc nhỏ, hoặc chiếc nhỏ quay vài vòng. Còn cả hai cùng âm thì không được, vì chẳng có bánh nào số răng dưới không.

*Sai số cộng dồn.* Hai giản phân cạnh nhau sai về hai phía ngược nhau, bên thiếu bên thừa. Một bên được tính xuôi, một bên tính ngược, nên hai cái sai dồn về cùng một phía. Vậy bánh pha tệ hơn chiếc nhỏ, và tệ hơn ít nhất bằng cả sai số của chiếc lớn.

Lý lẽ này chẳng dính gì đến lịch. Muốn đến gần con số nào cũng vậy, tính sau một vòng trọn thì chỉ các giản phân là tốt nhất. (Ở nóc có thể có một ngoại lệ, khi tầng ngay dưới nóc là $1$. Lúc đó nóc và tầng $1$ cùng có một răng, và chỉ chiếc thứ hai là tốt.)

::: {.verse}
**Bánh pha**

| Bánh nào không trong tháp
| Đều từ tháp pha ra:
| Bánh này thêm vài lượt,
| Bớt vài lượt bánh kia.
|
| Một bánh thì còn thiếu,
| Bánh kia lại đã thừa.
| Bớt thừa là thêm thiếu,
| Thiếu hơn cả khi chưa.
:::

## Tốt cho một vòng hay tốt cho một năm?

Giáo sư đeo kính vào. Đồng hồ của ông sai bao nhiêu sau một vòng trọn thì ông không quan tâm, ông nói, vì ông có sống lâu đến thế đâu. Ông chỉ cần biết mỗi năm sai bao nhiêu. Đó là một câu hỏi khác, và câu trả lời cũng khác.

Tính theo năm thì phải lấy sai số của cả vòng chia cho số răng, nên bánh to có lợi. Thử lấy $95$ răng với $23$ chốt. Sau một vòng, bánh này sai $0{,}009$ ngày, còn thua bánh $33$ răng với $0{,}0074$. Nhưng tính theo năm, $\frac{23}{95}$ chỉ lệch $0{,}00009$, trong khi $\frac8{33}$ lệch $0{,}00022$. Vậy bánh $95$ không nằm trong tháp mà vẫn gần đúng hơn bánh $33$.

Những chiếc bánh như thế không đứng bừa bãi. Giữa $\frac7{29}$ và $\frac{31}{128}$ có $\frac{15}{62}$ và $\frac{23}{95}$. Từ $\frac7{29}$, ta lấy tử cộng tử, mẫu cộng mẫu với $\frac8{33}$: cộng một lần, hai lần thì gặp chúng, cộng lần thứ ba thì tới $\frac{31}{128}$. Chúng là những bậc thang nối một tầng với tầng cách đó một tầng. Nếu chỗ lắp chỉ vừa bánh dưới $100$ răng mà muốn phân số gần nhất, ta chỉ có hai ứng viên: giản phân cuối cùng còn lắp vừa, và bậc thang cuối cùng còn lắp vừa. Bao nhiêu bánh khác cứ để trong hộp.

![Hình 4. Các bậc thang từ 7/29 tới 31/128. Phân số 23/95 gần 0,2422 hơn 8/33, tuy không nằm trong tháp.](figs/04-vi.svg)

| Ngày nhuận | Sai số mỗi năm, tính bằng ngày | Sai một ngày sau |
|---|---:|---:|
| $1$ ngày trong $4$ năm | $0{,}0078$ | $128$ năm |
| $7$ ngày trong $29$ năm | $0{,}00082$ | $1218$ năm |
| $8$ ngày trong $33$ năm | $0{,}00022$ | $4459$ năm |
| $97$ ngày trong $400$ năm | $0{,}0003$ | $3333$ năm |
| $31$ ngày trong $128$ năm | $0{,}00001$ | $80\,000$ năm |

Hàng thứ tư là tờ lịch treo trong bếp. Phân số của nó không có trong tháp, và chiếc bánh nhỏ $33$ răng còn làm tốt hơn. Nhưng chẳng ai phải mang bánh răng theo người, vì quy tắc ấy tính nhẩm được, và như thế cũng là một cách hay.

## Tầng mang số lớn là tin mừng

Một tầng mang số lớn trông như một gánh nặng, thật ra đó là lời khen dành cho phân số ngay phía trên. Sai số của một giản phân nhỏ hơn $1$ chia cho mẫu số của nó và mẫu số kế tiếp. Tầng sau lớn thì mẫu số kế tiếp lớn, và sai số vì thế nhỏ.

Nổi tiếng nhất là $\pi=[3;7,15,1,292,\dots]$. Dừng ngay trước $292$, ta được $\frac{355}{113}$. Một bánh xe đường kính một mét lăn $113$ vòng thì phải đi được $355$ mét. Bánh xe lệch chừng ba phần trăm milimét. Muốn tốt hơn, phải có mẫu số ít nhất là $16\,604$. Còn dừng trước $15$ thì được $\frac{22}7$, một phân số cũng đâu có tệ.

![Hình 5. Các giản phân của số pi và tầng kế tiếp của chúng. Tầng kế tiếp càng lớn, sai số nhân với q bình phương càng nhỏ.](figs/05-vi.svg)

## Bánh răng có thể tốt đến đâu?

Muốn so bánh lớn với bánh nhỏ cho công bằng, ta lấy sai số của $\frac pq$ nhân với $q^2$. Với giản phân, kết quả luôn nhỏ hơn $1$. Vậy số nào cũng có những chiếc bánh tốt tùy ý. Nói chính xác hơn: nếu chỉ được dùng nhiều nhất $N$ răng, bao giờ cũng có một chiếc bánh mà sai số sau một vòng nhỏ hơn $\frac1N$. Đó là giản phân cuối cùng còn vừa, vì giản phân kế tiếp đã có hơn $N$ răng.

Lại có một phép thử theo chiều ngược lại. Nếu kết quả dưới $\frac12$ thì phân số ấy chắc chắn là giản phân, chẳng cần dựng tháp cũng biết. Thử giả sử nó không phải là giản phân. Khi đó có một giản phân không nhiều răng hơn mà sau một vòng lại tốt hơn. Cả hai phân số đều ở sát con số cần tìm, nên cũng ở sát nhau. Nhưng hai phân số khác nhau với mẫu số $q$ và $r$ phải cách nhau ít nhất $\frac1{qr}$, và ở đó không đủ chỗ. Phép thử này chỉ bắt được phân số tốt, không bắt được mọi giản phân: $\frac{333}{106}$ là giản phân của $\pi$ mà vẫn trượt.

Có phải số nào cũng có kết quả thấp hơn $\frac12$ nhiều không? Thấp hơn một chút thì được, nhiều thì không. Số vô tỉ nào cũng có vô số phân số cho kết quả dưới $\frac1{\sqrt5}$, khoảng $0{,}447$. Rồi thôi, không hứa thêm được nữa. Với tỉ số vàng $[1;1,1,1,\dots]$, các kết quả là $0{,}451$; $0{,}446$; $0{,}448$; $0{,}447$ và cứ thế tụ về $\frac1{\sqrt5}$. Tháp của nó không có tầng nào lớn, nên nó không bao giờ có được một chiếc bánh thật tốt. Định lý cuối này ta tạm tin. Người ta chứng minh bằng ba giản phân liền nhau thay vì hai.

## Con đường đã đi

![Hình 6. Từ chiếc bánh tự hào nhất đến chiếc bánh tốt nhất.](figs/06-vi.svg)

Số răng không cho biết bánh tốt hay xấu. Bánh tốt là bánh nằm trong tháp, vì những bánh khác đều pha từ hai chiếc cạnh nhau, và sai số của hai chiếc ấy cộng dồn lại.

::: {.verse}
**Chiếc bánh ba mươi răng**

| Ba mươi răng sáng bóng ngời
| Nhìn sang bánh bốn, bật cười: răng đâu?
| Hai bên quay một vòng lâu,
| Về nơi xuất phát, xem nhau lệch gì.
|
| Bốn răng sai chút li ti,
| Ba mươi răng lại trễ đi sáu giờ.
| Bánh hay đâu phải là nhờ
| Nhiều răng sáng bóng, cứ chờ xem quay.
:::

Oliver treo chiếc bánh của mình trên cửa, chỗ ấy nó cứ việc sáng mà không hại đến ai. Đang đứng trên thang, cậu nhìn được trọn ngọn tháp của $\sqrt2$, và chỉ thấy toàn số hai. Tháp của $\pi$ thì có $7$, có $15$, có $1$, có $292$, cứ như ai gieo xúc xắc. Vì sao các tầng của một căn số lại ngăn nắp như vậy? Những căn số khác có thế không?

## Bí mật toán học

> Cho $x$ là số vô tỉ với các giản phân $\frac{p_n}{q_n}$.
>
> **Định lý 1 (xấp xỉ tốt nhất).** Nếu $1\le q<q_{n+1}$ và $\frac pq\ne\frac{p_n}{q_n}$ thì
>
> $$|qx-p|>|q_nx-p_n|.$$
>
> **Định lý 2 (Dirichlet).** Với mỗi số nguyên $N\ge1$, tồn tại các số nguyên $p$ và $q$ sao cho $1\le q\le N$ và $|qx-p|<\frac1N$.
>
> **Định lý 3 (Legendre).** Nếu $\left|x-\dfrac pq\right|<\dfrac1{2q^2}$ với $q\ge1$ thì $\dfrac pq$ là một giản phân của $x$.
>
> **Định lý 4 (Hurwitz).** Có vô số phân số thỏa mãn $\left|x-\dfrac pq\right|<\dfrac1{\sqrt5\,q^2}$. Với $x=\dfrac{1+\sqrt5}2$, không thể thay $\sqrt5$ bằng một số lớn hơn.
>
> **Phân số gần nhất với $q\le N$.** Cho $q_n\le N<q_{n+1}$ và gọi $t$ là phần nguyên của $\dfrac{N-q_{n-1}}{q_n}$. Phân số gần nhất là $\dfrac{p_n}{q_n}$ hoặc $\dfrac{p_{n-1}+t\,p_n}{q_{n-1}+t\,q_n}$.

Hai vạch $|\ |$ chỉ độ lớn, không kể dấu. Số $|qx-p|$ là sai số sau một vòng trọn, còn $\left|x-\frac pq\right|$ là sai số trong một năm. Chứng minh Định lý 1 chính là phép pha: $p=up_n+vp_{n+1}$ và $q=uq_n+vq_{n+1}$ với hai số nguyên $u,v$ trái dấu, nên trong $qx-p=u(q_nx-p_n)+v(q_{n+1}x-p_{n+1})$ hai số hạng cùng dấu.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Sai số sau một vòng | Bánh nhuận về tới nơi, sai $45$ phút | So bánh nhỏ với bánh lớn cho công bằng |
| Danh sách kỷ lục | Cả hộp chỉ có năm chiếc | Biết rằng giản phân là tốt nhất |
| Bánh pha | $25=29-4$, hai cái sai cộng dồn | Thấy vì sao bánh khác không thắng được |
| Bậc thang ở giữa | $\frac{15}{62}$ và $\frac{23}{95}$ trên đường tới $\frac{31}{128}$ | Tìm phân số gần nhất khi mẫu số bị giới hạn |
| Tầng kế tiếp lớn | Dừng ngay trước $292$ | Nhìn qua là chọn được phân số tốt |
| Phép thử $\frac1{2q^2}$ | Không đủ chỗ cho hai phân số | Nhận ra giản phân mà không cần dựng tháp |

## Thử nghĩ xem

1. Các giản phân của $\sqrt2$ bắt đầu bằng $\frac11,\frac32,\frac75$. Chiếc $\frac43$ có giữ kỷ lục không? Nó được pha từ những chiếc nào?
2. Nếu hai giản phân cạnh nhau cùng sai về một phía thì chứng minh hỏng ở đâu?
3. Một người bạn dùng $\frac{22}7$ thay cho $\pi$ mà không biết ngọn tháp là gì. Chỉ bằng một phép trừ, làm sao biết được đó là một giản phân? Bạn có thể dùng $\pi\approx3{,}14159$.

::: {.answers}
**Lời giải.** 1. Không. Sau một vòng, $\frac43$ sai $|3\sqrt2-4|\approx0{,}243$, trong khi $\frac32$ ít răng hơn mà chỉ sai $0{,}172$. Nó là $\frac75$ bớt đi $\frac32$: $4=7-3$ và $3=5-2$. 2. Khi đó hai sai số có thể bù cho nhau, và bánh pha có thể tốt hơn cả hai. Chứng minh cần đến hai quả chuông thay nhau reo. 3. $\frac{22}7\approx3{,}14286$, nên sai số khoảng $0{,}0013$. Phép thử đòi nhỏ hơn $\frac1{2\cdot49}\approx0{,}0102$, và điều này đúng.
:::

## Ghi chú lịch sử

**355 và 113 từ thế kỷ thứ năm.** Nhà toán học và thiên văn Trung Hoa Zu Chongzhi (429 đến 501) đưa ra hai phân số cho $\pi$: $22$ trên $7$ là giá trị gần đúng, $355$ trên $113$ là giá trị chính xác. Ông còn biết $\pi$ nằm giữa $3{,}1415926$ và $3{,}1415927$. Sách của ông đã mất, nên không ai biết chắc ông tìm ra phân số thứ hai bằng cách nào. Có người đoán rằng ông đã pha: từ $\frac31$ và $\frac{22}7$, ta được $\frac{3+16\cdot22}{1+16\cdot7}=\frac{355}{113}$. Lần pha này thì sai số bù được cho nhau, vì cả hai phần đều là cộng thêm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Zu Chongzhi", MacTutor History of Mathematics Archive.*

**Tờ lịch trong bếp.** Julius Caesar cho lịch cứ bốn năm có một ngày nhuận. Như vậy mỗi năm thừa $0{,}0078$ ngày, và đến thế kỷ mười sáu, ngày đầu xuân đã lùi từ $23$ tháng Ba về $11$ tháng Ba. Năm $1582$, Giáo hoàng Gregory XIII định ra $97$ ngày nhuận trong $400$ năm: các năm $1700$, $1800$ và $1900$ không nhuận, còn $1600$ và $2000$ thì nhuận. Trung bình một năm dài $365{,}2425$ ngày, và phải sau khoảng $3300$ năm lịch mới sai một ngày. Đó vẫn là chiếc bánh bốn răng của Caesar, chỉ khác là cứ bốn trăm năm có người lấy tay rút ra ba cái chốt.

*Nguồn: United States Naval Observatory, Astronomical Applications Department, "Leap Years".*
