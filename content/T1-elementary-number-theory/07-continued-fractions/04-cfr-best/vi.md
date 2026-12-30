---
title: Chiếc bánh răng tốt nhất trong hộp
form: 2
quote: "Răng tôi đủ ba mươi chiếc, chiếc nào cũng là răng thật. Còn đòi gì hơn ở một cái bánh nữa?"
by: "Chiếc bánh nằm trên cùng"
---

Trong hộp, chiếc bánh răng nào cũng tự thấy mình chẳng kém ai. Hộp để mở nắp trên bàn thợ, bên trong đủ các cỡ, từ bốn răng đến hơn trăm răng. Trên cùng là một chiếc mới tinh, ba mươi răng, sáng loáng, Oliver tự tay cắt mất đúng ba ngày.

Giáo sư Abel vừa lên tới làng, tay ôm chiếc đồng hồ lịch bằng đồng nặng trịch, thứ đồng hồ chỉ ngày trong năm và thỉnh thoảng cũng chỉ đúng. Một năm dài khoảng $365{,}2422$ ngày. Đồng hồ đếm đủ $365$ ngày là sang năm mới, nên mỗi năm hụt mất $0{,}2422$ ngày. Muốn bù lại, người ta lắp thêm một bánh nhuận. Bánh nhuận $4$ răng quay một vòng hết bốn năm, và trên một chiếc răng có gắn một cái chốt, chốt ấy cộng thêm một ngày. Bánh nhiều răng hơn thì gắn được nhiều chốt hơn. "Tôi biết trước sau gì đồng hồ cũng sai," Giáo sư nói. "Tôi chỉ mong sai càng muộn càng tốt."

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

Dù có chia đều cái sai ấy ra từng năm, bánh ba mươi răng vẫn thua bánh bốn răng.

Sau đó Alice thử hết các bánh từ $1$ đến $128$ răng và lập một danh sách kỷ lục. Chiếc bánh nào sau một vòng sai ít hơn tất cả những bánh ít răng hơn thì được ghi tên. Chỉ có năm chiếc được ghi: $1$, $4$, $29$, $33$ và $128$. Những chiếc còn lại đều thua một chiếc nhỏ hơn mình.

![Hình 2. Sai số sau một vòng của mọi chiếc bánh cho tới 40 răng. Các bánh màu cam giữ kỷ lục, bánh của Oliver màu xám. Kỷ lục thứ năm, 128, nằm ngoài hình.](figs/02-vi.svg)

## Ai giữ kỷ lục?

Bác Urradom chẳng thử chiếc nào. Bác đo số $0{,}2422$ theo cách quen thuộc, lấy phần nguyên, giữ phần dư, đem $1$ chia cho phần dư, rồi viết ra ngọn tháp $0{,}2422=[0;4,7,1,3,\dots]$. Các giản phân, tức là các phân số của những tầng trên, là

$$\frac01,\quad\frac14,\quad\frac7{29},\quad\frac8{33},\quad\frac{31}{128}.$$

Đúng năm chiếc giữ kỷ lục, không sót chiếc nào. Nhưng sao ngọn tháp lại biết ai thắng? Biết đâu vẫn có một chiếc bánh khôn ngoan ở ngoài tháp mà lại giỏi hơn?

## Bánh ngoài tháp là bánh ghép

Hãy xem chiếc bánh $25$ răng. Số chốt hợp nhất với bánh này là $6$. Bánh $25$ không giữ kỷ lục, nhưng đứng giữa hai chiếc giữ kỷ lục là $4$ và $29$, và ghép được từ chính hai chiếc ấy: $25=29-4$ răng, $6=7-1$ chốt. Sai số vì thế cũng trừ cho nhau:

$$0{,}0238-(-0{,}0312)=0{,}0238+0{,}0312=0{,}055.$$

Bánh $29$ sai về một phía, bánh $4$ sai về phía kia. Bớt một cái sai âm cũng là cộng thêm một cái sai dương. Hai cái sai chẳng bù cho nhau chút nào, và bánh $25$ tệ hơn cả hai.

![Hình 3. Bớt một bước sang trái thì cũng như đi thêm một bước sang phải.](figs/03-vi.svg)

Bây giờ ta ghép chiếc bánh của Oliver, $30$ răng và $7$ chốt. Lấy hai giản phân cạnh nhau là bánh $29$ và bánh $33$, bánh thứ nhất $u$ lần, bánh thứ hai $v$ lần. Răng phải đủ mà chốt cũng phải đủ:

$$29u+33v=30,\qquad 7u+8v=7.$$

Muốn làm mất $v$, ta nhân dòng thứ nhất với $8$, dòng thứ hai với $33$. Khi đó cả hai dòng đều có $264v$:

$$232u+264v=240,\qquad 231u+264v=231.$$

Trừ đi thì được ngay $u=9$. Dòng số chốt bây giờ là $63+8v=7$, nên $v=-7$. Bánh của Oliver là chín vòng của bánh $29$ bớt đi bảy vòng của bánh $33$. Sai số cũng tính y như thế:

$$9\cdot0{,}0238-7\cdot(-0{,}0074)=0{,}2142+0{,}0518=0{,}266.$$

Đúng là sai số lúc nãy của cậu. Hai phần lại dồn về cùng một phía.

Trong chuyện này, cái gì là may, cái gì lúc nào cũng đúng? Lấy hai giản phân cạnh nhau bất kỳ trong một ngọn tháp, và một chiếc bánh bất kỳ ít răng hơn chiếc lớn trong hai chiếc ấy.

*Hai số $u$ và $v$ là số nguyên.* Sau cùng, đứng trước $u$ là $232-231=1$. Đó là $29\cdot8-7\cdot33$, hiệu của hai tích nhân chéo, mà với hai giản phân cạnh nhau thì hiệu ấy luôn là $1$ hoặc $-1$. Không phải chia gì cả nên không có phân số nào sinh ra.

*Một số dương, một số âm.* Hai số cùng dương thì thành quá nhiều răng, hai số cùng âm thì số răng xuống dưới không. (Nếu $v$ bằng $0$ thì đó chỉ là chiếc nhỏ quay một hay vài vòng.)

*Sai số cộng dồn.* Hai giản phân cạnh nhau sai về hai phía, mà một chiếc lại được tính ngược. Thế là hai cái sai dồn về cùng một phía, và bánh ghép tệ hơn chiếc nhỏ.

Lý lẽ này chẳng dính gì đến lịch. Muốn đến gần con số nào cũng vậy, tính sau một vòng trọn thì chiếc bánh tốt nhất luôn là một giản phân.

::: {.verse}
**Bánh ghép**

| Bánh nào không trong tháp
| Cũng từ tháp mà ra:
| Thêm vài vòng bánh nọ,
| Bớt bánh kia dăm ba.
|
| Một bánh thì còn thiếu,
| Bánh kia lại đã thừa.
| Bớt thừa là thêm thiếu,
| Còn tệ hơn lúc xưa.
:::

## Tính theo vòng hay tính theo năm?

Giáo sư đeo kính vào. Ông bảo mình có sống được đến hết một vòng đâu. Ông chỉ muốn biết mỗi năm sai bao nhiêu. Đó là một câu hỏi khác, và câu trả lời cũng khác.

Tính theo năm thì phải lấy sai số của cả vòng chia cho số răng, nên bánh to có lợi. Thử lấy $95$ răng với $23$ chốt. Sau một vòng, bánh này sai $0{,}009$ ngày, còn thua bánh $33$ răng với $0{,}0074$. Nhưng tính theo năm, $\frac{23}{95}$ chỉ lệch $0{,}00009$, trong khi $\frac8{33}$ lệch $0{,}00022$. Vậy bánh $95$ không nằm trong tháp mà vẫn gần đúng hơn bánh $33$.

Những chiếc bánh như thế không đứng bừa bãi. Bắt đầu từ $\frac7{29}$, ta cộng thêm $\frac8{33}$ nhiều lần, tử cộng tử, mẫu cộng mẫu. Lần đầu được $\frac{15}{62}$, lần sau được $\frac{23}{95}$, lần thứ ba thì tới $\frac{31}{128}$, tức là giản phân đứng sau $\frac8{33}$. Nếu chỗ lắp chỉ vừa bánh dưới $100$ răng mà muốn phân số gần nhất, ta chỉ có hai ứng viên: giản phân cuối cùng còn lắp vừa, ở đây là $\frac8{33}$, và bậc thang cuối cùng còn lắp vừa, ở đây là $\frac{23}{95}$. (Quy tắc này ta tạm tin.)

![Hình 4. Các bậc thang từ 7/29 tới 31/128. Phân số 23/95 gần 0,2422 hơn 8/33, tuy không nằm trong tháp.](figs/04-vi.svg)

| Ngày nhuận | Sai số mỗi năm, tính bằng ngày | Sai một ngày sau |
|---|---:|---:|
| $1$ ngày trong $4$ năm | $0{,}0078$ | $128$ năm |
| $7$ ngày trong $29$ năm | $0{,}00082$ | $1218$ năm |
| $8$ ngày trong $33$ năm | $0{,}00022$ | $4459$ năm |
| $97$ ngày trong $400$ năm | $0{,}0003$ | $3333$ năm |
| $31$ ngày trong $128$ năm | $0{,}00001$ | $80\,000$ năm |

Hàng thứ tư là tờ lịch treo trong bếp. Chiếc bánh nhỏ $33$ răng còn làm tốt hơn, nhưng quy tắc của tờ lịch thì tính nhẩm được.

## Tầng mang số lớn là tin mừng

Một tầng mang số lớn trông như một gánh nặng, thật ra đó là lời khen dành cho phân số ngay phía trên. Sai số mỗi năm của một giản phân nhỏ hơn $1$ chia cho mẫu số của nó và mẫu số kế tiếp. Tầng sau lớn thì mẫu số kế tiếp lớn, và sai số vì thế nhỏ.

Nổi tiếng nhất là $\pi=[3;7,15,1,292,\dots]$, chu vi hình tròn chia cho đường kính. Dừng ngay trước $292$, ta được $\frac{355}{113}$. Một bánh xe đường kính một mét lăn $113$ vòng thì phải đi được $355$ mét. Bánh xe chỉ lệch chừng $0{,}03$ milimét. Muốn tốt hơn, phải có mẫu số ít nhất là $16\,604$. Còn dừng trước $15$ thì được $\frac{22}7$ quen thuộc.

Hình 5 lấy sai số mỗi năm nhân với $q^2$. Mẫu số kế tiếp không nhỏ hơn $q$, nên sai số của giản phân luôn nhỏ hơn $1$ chia cho $q\cdot q$. Tích ấy cho thấy bánh tốt hơn mức mà cỡ của bánh hứa hẹn bao nhiêu.

![Hình 5. Các giản phân của số pi và tầng kế tiếp của chúng. Tầng kế tiếp càng lớn, sai số nhân với q bình phương càng nhỏ.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ chiếc bánh tự hào nhất đến chiếc bánh tốt nhất.](figs/06-vi.svg)

Số răng không cho biết bánh tốt hay xấu. Tính theo vòng thì bánh trong tháp tốt nhất, vì những bánh khác đều ghép từ hai chiếc cạnh nhau, mà sai số của hai chiếc ấy cộng dồn. Tính theo năm thì một bậc thang ở giữa hai tầng cũng có thể thắng.

::: {.verse}
**Chiếc bánh ba mươi răng**

| Ba mươi răng sáng bóng ngời
| Nhìn sang bánh bốn, bật cười: răng đâu?
| Hai bên quay trọn như nhau,
| Về nơi xuất phát, trước sau lệch gì?
|
| Bốn răng sai chút li ti,
| Ba mươi răng lại trễ đi sáu giờ.
| Bánh hay đâu phải là nhờ
| Răng nhiều, mà tháp đã chờ sẵn tên.
:::

Oliver treo chiếc bánh của mình trên cửa, cho bánh cứ việc sáng mà không hại đến ai. Đang đứng trên thang, cậu nhìn được trọn ngọn tháp của $\sqrt2$, và chỉ thấy toàn số hai. Tháp của $\pi$ thì có $7$, có $15$, có $1$, có $292$, cứ như ai gieo xúc xắc. Vì sao các tầng của một căn bậc hai lại ngăn nắp như vậy? Những căn bậc hai khác có thế không?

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

Hai vạch $|\ |$ chỉ độ lớn, không kể dấu. Số $|qx-p|$ là sai số sau một vòng trọn, còn $\left|x-\frac pq\right|$ là sai số trong một năm. Chứng minh Định lý 1 chính là phép ghép: $p=up_n+vp_{n+1}$ và $q=uq_n+vq_{n+1}$ với hai số nguyên $u,v$ trái dấu, nên trong $qx-p=u(q_nx-p_n)+v(q_{n+1}x-p_{n+1})$ hai số hạng cùng dấu.

(Nếu tầng $1$ mang số $1$ thì nóc và tầng $1$ cùng có một răng, và chỉ tầng $1$ là bánh tốt.)

Định lý 2 chỉ cần giản phân cuối cùng có không quá $N$ răng, vì giản phân kế tiếp đã có hơn $N$ răng. Định lý 3 là một phép thử không cần dựng tháp: $\frac{22}7$ lệch $\pi$ khoảng $0{,}0013$, nhỏ hơn $\frac1{98}$, nên $\frac{22}7$ là một giản phân. Lý do là không đủ chỗ. Giả sử $\frac pq$ không phải là giản phân. Khi đó có một giản phân với $r\le q$ răng mà sau một vòng lại tốt hơn. Hai phân số ấy cách nhau chưa đến $\frac1{2q^2}+\frac1{2qr}\le\frac1{qr}$, trong khi hai phân số khác nhau với các mẫu số ấy phải cách nhau ít nhất $\frac1{qr}$. Không phải giản phân nào cũng qua được phép thử: $\frac{333}{106}$ thì trượt.

Định lý 4 ta tạm tin. Định lý này cho biết số vô tỉ nào cũng có những chiếc bánh ít nhất tốt đến mức nào. Với tỉ số vàng, sai số nhân $q^2$ lần lượt là $0{,}618$; $0{,}382$; $0{,}472$; $0{,}438$; $0{,}451$; $0{,}446$; $0{,}448$; $0{,}447$ và cứ thế tụ về $\frac1{\sqrt5}$, khoảng $0{,}447$. Tháp này không có tầng nào lớn, nên không bao giờ có được một chiếc bánh thật tốt.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Sai số sau một vòng | Bánh nhuận về tới nơi, sai $45$ phút | So bánh nhỏ với bánh lớn cho công bằng |
| Danh sách kỷ lục | Cả hộp chỉ có năm chiếc | Biết rằng giản phân là tốt nhất |
| Bánh ghép | $25=29-4$, hai cái sai cộng dồn | Thấy vì sao bánh khác không thắng được |
| Bậc thang ở giữa | $\frac{15}{62}$ và $\frac{23}{95}$ trên đường tới $\frac{31}{128}$ | Tìm phân số gần nhất khi mẫu số bị giới hạn |
| Tầng kế tiếp lớn | Dừng ngay trước $292$ | Nhìn qua là chọn được phân số tốt |
| Phép thử $\frac1{2q^2}$ | Không đủ chỗ cho hai phân số | Nhận ra giản phân mà không cần dựng tháp |

## Thử nghĩ xem

1. Các giản phân của $\sqrt2$ bắt đầu bằng $\frac11,\frac32,\frac75$. Chiếc $\frac43$ có giữ kỷ lục không? Chiếc ấy ghép từ những chiếc nào?
2. Nếu hai giản phân cạnh nhau cùng sai về một phía thì chứng minh hỏng ở đâu?
3. Một người bạn dùng $\frac{22}7$ thay cho $\pi$ mà không biết ngọn tháp là gì. Chỉ bằng một phép trừ, làm sao biết được đó là một giản phân? Bạn có thể dùng $\pi\approx3{,}14159$.

::: {.answers}
**Lời giải.** 1. Không. Sau một vòng, $\frac43$ sai $|3\sqrt2-4|\approx0{,}243$, trong khi $\frac32$ ít răng hơn mà chỉ sai $0{,}172$. Chiếc ấy là $\frac75$ bớt đi $\frac32$: $4=7-3$ và $3=5-2$. 2. Khi đó hai sai số có thể bù cho nhau, và bánh ghép có thể tốt hơn cả hai. Chứng minh cần đến hai quả chuông thay nhau reo. 3. $\frac{22}7\approx3{,}14286$, nên sai số khoảng $0{,}0013$. Phép thử đòi nhỏ hơn $\frac1{2\cdot49}\approx0{,}0102$, và điều này đúng.
:::

## Ghi chú lịch sử

**355 và 113 từ thế kỷ thứ năm.** Nhà toán học và thiên văn Trung Hoa Zu Chongzhi (Tổ Xung Chi, 429 đến 501) đưa ra hai phân số cho $\pi$: $22$ trên $7$ là giá trị gần đúng, $355$ trên $113$ là giá trị chính xác. Ông còn biết $\pi$ nằm giữa $3{,}1415926$ và $3{,}1415927$. Sách của ông đã mất, nên không ai biết chắc ông tìm ra phân số thứ hai bằng cách nào. Có người đoán rằng ông đã ghép: từ $\frac31$ và $\frac{22}7$, ta được $\frac{3+16\cdot22}{1+16\cdot7}=\frac{355}{113}$. Lần ghép này thì sai số bù được cho nhau, vì cả hai phần đều là cộng thêm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Zu Chongzhi", MacTutor History of Mathematics Archive.*

**Tờ lịch trong bếp.** Julius Caesar cho lịch cứ bốn năm có một ngày nhuận. Như vậy mỗi năm thừa $0{,}0078$ ngày, và đến thế kỷ mười sáu, ngày xuân phân đã lùi từ $23$ tháng Ba về $11$ tháng Ba. Năm $1582$, Giáo hoàng Gregory XIII định ra $97$ ngày nhuận trong $400$ năm: các năm $1700$, $1800$ và $1900$ không nhuận, còn $1600$ và $2000$ thì nhuận. Trung bình một năm dài $365{,}2425$ ngày, và phải sau khoảng $3300$ năm lịch mới sai một ngày. Đó vẫn là chiếc bánh bốn răng của Caesar, chỉ khác là cứ bốn trăm năm có người lấy tay rút ra ba cái chốt.

*Nguồn: United States Naval Observatory, Astronomical Applications Department, "Leap Years".*
