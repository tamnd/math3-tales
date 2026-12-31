---
title: Nhỏ hơn cả nhỏ
form: 2
quote: "Chưa ai dám chê tôi bé trước mặt tôi. Họ có tìm ra mặt tôi đâu."
by: "Một con bọ chét, khi được hỏi về đường công danh"
---

Từ tám giờ sáng Oliver đã sốt sắng giúp việc. Dưới bàn người sao chép có hai cái sọt giấy vụn, cả hai gần đầy, và cậu dọn luôn cả mặt bàn. Trên một bản vẽ nhỏ của nhà ga, cậu phủi đi mọi thứ mỏng hơn một milimét. Mười giờ, bác thợ vẽ tường từ nhà ga quay về. Như mọi lần, bác phóng bản vẽ lên một nghìn lần, rồi vẽ lên tường khúc tay vịn còn thiếu của cầu thang. Giờ thì tay vịn vẽ thấp hơn tay vịn thật cả một bề ngang bàn tay. Một cụ ông đã vịn vào đó, và sau đó cụ quay ra trách bức tường.

Bản vẽ ấy chỉ rộng một milimét, tính từ cây đinh ra mép. Ở mép, Oliver đã bỏ đi một mảnh bằng một phần mười milimét. Lên tường, một milimét thành một mét, và một phần mười ấy thành mười xentimét.

Thế nhưng ngày nào người sao chép cũng vứt đi vài mảnh mà có ai kêu ca gì. Một thứ phải nhỏ tới mức nào thì mới bỏ đi được?

## Nhỏ so với cái gì?

So với bàn tay, một phần mười milimét là nhỏ. So với một milimét thì nó là một phần mười, và phóng to bao nhiêu nó vẫn cứ là một phần mười. Vậy nhìn riêng một mảnh thì không biết được nó có nhỏ hay không. Phải nói rõ là so với cái gì. Với một bản chép, thứ đem ra so là khoảng cách tới cây đinh. Gọi khoảng cách ấy là $h$, tính bằng mét.

Người sao chép đem ba mảnh ra thử. Mảnh thứ nhất là của Oliver, bằng một phần mười $h$. Mảnh thứ hai là $h^2$. Mảnh thứ ba là $100h^2$, trông đáng ngại hơn cả. Bà tiến lại cây đinh mỗi lúc một gần, và lần nào cũng phóng bản vẽ lên cho tới khi $h$ dài đúng một mét trên tường. Lúc ấy mỗi mảnh dài bao nhiêu?

| Khoảng cách $h$ | $h/10$ trên tường | $h^2$ trên tường | $100h^2$ trên tường |
|---|---:|---:|---:|
| 0,1 | 10 cm | 10 cm | 10 m |
| 0,01 | 10 cm | 1 cm | 1 m |
| 0,001 | 10 cm | 1 mm | 10 cm |
| 0,0001 | 10 cm | 0,1 mm | 1 cm |
| 0,00001 | 10 cm | 0,01 mm | 1 mm |

Oliver tưởng mảnh thứ ba sẽ làm hỏng mọi bức tường. Lúc đầu thì đúng thế, nó vươn qua cả mái nhà ga. Nhưng lại gần mười lần thì nó ngắn đi mười lần, và cứ vậy mãi. Còn một phần mười của cậu thì vẫn y nguyên.

![Hình 1. Ba mảnh trên tường, ở năm khoảng cách. Mỗi nấc của thang đo là mười lần. Hai mảnh nhỏ dần mãi, còn mảnh một phần mười đứng yên.](figs/01-vi.svg)

## Hai cái sọt

Vậy điều cần hỏi là chuyện xảy ra trên đường tới cây đinh, chứ không phải ở riêng một khoảng cách nào. Đây là một ván cược, giống các ván cược ở Chương 3. Một người nêu ra một phần của $h$, bé đến đâu cũng được. Người kia phải đáp lại bằng một khoảng cách, và từ đó vào tới cây đinh, mảnh không được vượt quá phần đã nêu.

Oliver nêu một phần trăm. Với $h^2$, người sao chép đáp $h=0{,}01$, vì từ đó trở vào, $h\cdot h$ nhiều nhất là một phần trăm của $h$. Với $100h^2$, bà đáp $h=0{,}0001$. Cậu nêu một phần nghìn, bà lại gần thêm mười lần. Cậu nêu phần nào bà cũng có lời đáp. Nhưng với $h/10$ thì mới tới một phần hai mươi bà đã thua. Một phần mười lớn hơn một phần hai mươi, ở khoảng cách nào cũng thế.

| Phần Oliver nêu | Lời đáp cho $h^2$ | Lời đáp cho $100h^2$ | Lời đáp cho $h/10$ |
|---|---:|---:|---|
| một phần mười | 0,1 | 0,001 | khoảng cách nào cũng được |
| một phần trăm | 0,01 | 0,0001 | không có |
| một phần nghìn | 0,001 | 0,00001 | không có |

Thứ tự ở đây rất quan trọng. Phải nêu phần trước, rồi mới đáp khoảng cách. Nếu người sao chép phải đi trước thì cả $h^2$ cũng thua, vì khoảng cách đã cố định thì thể nào cũng có một phần quá nhỏ đối với nó.

Mảnh nào giúp người sao chép thắng mọi ván cược như thế thì gọi là **o nhỏ của $h$**, viết là $o(h)$. Nó vào sọt bên trái, và khi vẽ vạch dốc ta được phép bỏ những gì nằm trong sọt này. Sọt bên phải đựng những mảnh mà ở gần cây đinh không vượt quá một số cố định nhân với $h$. Đó là **O lớn của $h$**, viết là $O(h)$. Một mảnh như $h/10$, hay như $7h$, thuộc về sọt này. Chúng cũng nhỏ, nhưng chỉ nhỏ như chính $h$, và ta còn cần tới chúng. (Thứ gì được vào sọt trái thì cũng có quyền vào sọt phải. Người sao chép phân loại kỹ nên không để lẫn.)

Oliver đã bỏ mảnh một phần mười của mình vào nhầm sọt.

![Hình 2. Hai cái sọt. Bên trái là những mảnh mà trên đường tới cây đinh sẽ nhỏ hơn mọi phần của h. Bên phải là những mảnh luôn giữ một phần của h.](figs/02-vi.svg)

::: {.verse}
**Đứng cạnh con bò**

| Bọ chét nhỏ hơn mèo,
|     Mèo lại nhỏ hơn bò.
| Đứng một mình, ai biết
|     Là nhỏ hay là to?
|
| Dắt cả hai cùng bước
|     Tới cây đinh, so mãi.
| Kẻ teo dần thì vứt,
|     Kẻ không teo, giữ lại.
:::

## Tên một loại, không phải một số

Nhãn trên sọt ghi $o(h)$, và người ta dễ muốn tính với nó như với một con số. Oliver thử viết $o(h)-o(h)=0$. Người sao chép lấy trong sọt ra $h^2$, rồi $h^3$, và bảo cậu trừ đi. Còn lại $h^2-h^3$, đâu phải số $0$.

Ký hiệu $o(h)$ là tên của một loại, giống như "một cái mũ". Viết "cái này là $o(h)$" nghĩa là: cái này thuộc loại ấy. Hai mảnh trong sọt có thể khác nhau, nhưng hiệu của chúng lại rơi vào chính sọt đó. Có mấy quy tắc, và mỗi quy tắc là một ván cược đã thắng:

- **Cộng.** Nếu mỗi mảnh không vượt quá một nửa phần đã nêu thì cả hai gộp lại không vượt quá phần ấy. Vậy $o(h)+o(h)$ vẫn là $o(h)$, và phép trừ cũng thế.
- **Nhân với một số cố định.** $100h^2$ đã cho thấy điều này. Chỉ cần lại gần hơn.
- **Nhân với nhau.** Một mảnh nhỏ hơn mọi phần của $h$, đem nhân với $h$, thì nhỏ hơn mọi phần của $h^2$. Vậy $h^2$ cũng có một cái sọt riêng, gọi là $o(h^2)$, $h^3$ cũng có, và cứ thế tiếp. $h^3$ nằm trong sọt $o(h^2)$, còn chính $h^2$ thì không.
- **Chia.** Không được chia mảnh nọ trong sọt cho mảnh kia. $h^2$ và $h^3$ đều ở trong sọt đầu tiên, nhưng $\frac{h^2}{h^3}=\frac1h$ lại lớn vô hạn khi tới gần cây đinh. Còn chia cho một lũy thừa đã biết thì được. Một mảnh trong sọt $o(h^2)$, đem chia cho $h^2$, sẽ về $0$ khi tới gần cây đinh, vì ván cược nói đúng điều ấy.

## Vạch dốc để sót lại gì

Đến đây chữ "tiếp tuyến" có một nghĩa rất rõ. Chiếc loa kèn $e^h$ với cây đinh tại $0$ có vạch dốc $1+h$. Bên cạnh đó Alice kẻ một đường thẳng khác qua cây đinh, đường $1+1{,}1h$, trông cũng khéo không kém. Cô xem cái mà mỗi đường để sót lại bằng mấy phần của $h$.

| $h$ | $e^h-(1+h)$ | bằng mấy phần của $h$ | với đường $1+1{,}1h$ |
|---|---:|---:|---:|
| 0,1 | 0,00517 | 0,0517 | −0,0483 |
| 0,01 | 0,0000502 | 0,0050 | −0,0950 |
| 0,001 | 0,0000005 | 0,0005 | −0,0995 |

Tại $h=0{,}1$, đường kẻ sai còn sát hơn một chút. Nhưng phần sót của nó cứ ở quanh một phần mười mãi, còn phần sót của vạch dốc thì teo đi. Một đường cong có đạo hàm ở cây đinh đúng khi có một đường thẳng qua cây đinh chỉ để sót $o(h)$. Đường thẳng như thế không bao giờ có quá một, và nó chính là tiếp tuyến.

![Hình 3. Cái mà hai đường thẳng để sót lại, so với h. Tại 0,1 đường kẻ sai còn sát hơn. Đến cây đinh thì chỉ có vạch dốc về tới số 0.](figs/03-vi.svg)

Các bản chép tốt hơn thì để sót ít hơn. Truyện thứ hai của chương đã tìm ra rằng $T_2$ sai nhiều nhất $\frac{Mh^3}{6}$, với $M$ là một cái trần của đạo hàm cấp ba. So với $h^2$, đó là nhiều nhất $\frac{Mh}6$ phần, và số này dần về $0$. Vậy $T_2$ để sót $o(h^2)$, và cũng theo cách ấy $T_n$ để sót $o(h^n)$. Điều này còn đúng cả khi không có cái trần nào, miễn là các con số dưới cây đinh tồn tại. Phần bí mật ở cuối truyện có phác qua lý do.

Đừng lẫn chuyện này với lời hứa. Lời hứa nói: ở chỗ này, sai nhiều nhất ngần này. Còn cái sọt thì không ghi con số nào. Nó nói về điều xảy ra trên đường tới cây đinh, còn ở một khoảng cách cho trước thì nó không nói gì. Bác thợ vẽ tường cần lời hứa. Còn người sao chép dùng cái sọt để tìm bản chép mà đỡ tốn công, như ngay buổi chiều hôm đó.

## Cái chuông

Hai giờ chiều, bác thợ đúc chuông đến đặt hàng. Đường viền của cái chuông mới là $\frac1{1+x^2}$, cây đinh ở đỉnh chuông. Bác cần các con số dưới cây đinh, tới số thứ tư, và cần trước giờ uống trà. Alice bắt tay tính đạo hàm. Các đạo hàm cứ dài thêm mãi, và đạo hàm cấp bốn là

$$\frac{24\,(5x^4-10x^2+1)}{(1+x^2)^5},$$

ngốn của cô hết một tờ giấy và gần hết lòng kiên nhẫn.

Người sao chép chỉ cần một dòng. Cầu trượt trong truyện đầu có một bản chép mà bà đã thuộc, $\frac1{1-u}=1+u+u^2+\frac{u^3}{1-u}$. Bà đặt $-x^2$ vào chỗ của $u$:

$$\frac1{1+x^2}=1-x^2+x^4-\frac{x^6}{1+x^2}.$$

Mảnh cuối nhiều nhất là $x^6$. So với $x^4$, nó nhiều nhất là $x^2$ phần, vậy nó vào sọt $o(x^4)$. Còn lại $1-x^2+x^4$, một đa thức bậc bốn. Nó chỉ lệch cái chuông một mảnh nằm trong sọt $o(x^4)$.

Nhưng đó có phải là bản chép $T_4$ không? Biết đâu còn một đa thức nữa cũng tốt như thế mà mang những con số khác. Không có đâu, và lý do thì ngắn. Giả sử hai đa thức bậc không quá hai cùng lệch một đường cong có $o(h^2)$. Khi đó hiệu của chúng, $a+bh+ch^2$, cũng nằm trong sọt $o(h^2)$. Lại gần cây đinh, hiệu này tiến dần tới $a$, vậy $a$ phải bằng $0$. Phần còn lại, đem chia cho $h^2$, là $\frac bh+c$. Nếu $b$ khác $0$ thì số ấy lớn lên mãi, vậy $b=0$. Lúc này số ấy bằng $c$ ở mọi khoảng cách, nên $c=0$ nốt. Hai đa thức là một. Với bậc bốn, ta chỉ cần làm thêm hai bước như vậy.

Vậy tìm ra bản chép bằng cách nào cũng được. Nếu nó có bậc không quá $n$ và chỉ để sót $o(x^n)$ thì nó là $T_n$. Con số thứ $k$ ở cây đinh bằng $k!$ nhân với hệ số của lũy thừa $k$, nên dưới cây đinh của cái chuông có $1,\,0,\,-2,\,0,\,24$. Alice đặt $x=0$ vào phân số dài của mình và cũng được $24$.

![Hình 4. Cái chuông màu xám và bản chép của nó, tìm ra mà không cần một đạo hàm nào.](figs/04-vi.svg)

Cũng theo cách ấy, ta nhân được hai bản chép với nhau. Muốn chép $\frac{\sqrt{1+x}}{1-x}$ tới $x^2$, lấy bản chép của đường căn và bản chép của cầu trượt, nhân từng mảnh bên này với từng mảnh bên kia, rồi bỏ mọi thứ có $x^3$ hoặc lũy thừa cao hơn.

![Hình 5. Tích của hai bản chép. Các ô màu xám vào sọt. Các ô có màu cho 1, rồi ba phần hai x, rồi mười một phần tám x bình phương.](figs/05-vi.svg)

$$\frac{\sqrt{1+x}}{1-x}=1+\frac32x+\frac{11}8x^2+o(x^2).$$

Cái sọt còn giúp được cả khi máy tính bỏ cuộc. Gần $0$, phân số $\frac{\sqrt{1+x}-1-\frac x2}{x^2}$ đi về đâu? Tại $x=0{,}00001$, máy tính có mười chữ số sau dấu phẩy trả lời $0$, vì tử số chỉ cỡ $-0{,}0000000000125$ và đã rơi khỏi màn hình. Bản chép của đường căn thì cho biết tử số là $-\frac{x^2}8+o(x^2)$. Giờ ta chia cho $x^2$, một lũy thừa đã biết. Phần đầu cho $-\frac18$, phần trong sọt về $0$, vậy phân số tiến dần tới $-\frac18$.

Nước còn chưa sôi, bác thợ đúc chuông đã có đủ năm con số. Tối đến, người sao chép nhóm lò bằng giấy trong sọt bên trái. Lần này trong sọt chẳng có gì khiến ai phải tiếc.

## Con đường đã đi

![Hình 6. Đường đi của truyện này. Từ ván cược sinh ra hai cái sọt, và sọt bên trái có ba cách dùng.](figs/06-vi.svg)

::: {.verse}
**Hai cái mũ**

| Mũ trừ mũ hẳn là không,
| Oliver tính trong lòng chắc ăn.
| Mũ kia bằng nỉ có vằn,
| Mũ này bằng cói, chẳng ăn nhập gì.
| Nhỏ mà trừ nhỏ, có khi
| Vẫn còn chút nhỏ, nhớ ghi điều này:
| Cộng, trừ, nhân, cứ thẳng tay,
| Chia nhau thì chớ, có ngày to ra.
:::

Dưới đáy sọt còn sót một mẩu giấy, và Oliver kịp giơ nó lên soi trước khi nó vào lò. Độ cao bằng 0, độ dốc bằng 0, độ uốn bằng 0, cứ thế cho tới mép giấy. Vứt nó đi thì có vẻ chẳng mất gì. Nhưng một mẩu giấy toàn số 0 liệu có thể thuộc về một đường cong không hề phẳng?

## Bí mật toán học

> **o nhỏ.** $f(x)=o(g(x))$ khi $x\to a$ nghĩa là: với mỗi $\varepsilon>0$ có một $\delta>0$ sao cho $|f(x)|\le\varepsilon|g(x)|$ hễ $0<|x-a|<\delta$.
>
> **O lớn.** $f(x)=O(g(x))$ khi $x\to a$ nghĩa là: có $C>0$ và $\delta>0$ sao cho $|f(x)|\le C|g(x)|$ hễ $0<|x-a|<\delta$.
>
> **Định lý Taylor với phần dư Peano.** Cho $n\ge1$, $f$ có đạo hàm đến cấp $n-1$ trên một khoảng mở chứa $a$, và $f^{(n)}(a)$ tồn tại. Khi đó $f(x)=T_n(x)+o\big((x-a)^n\big)$ khi $x\to a$.
>
> **Chỉ có một.** Nếu thêm vào đó $p$ là đa thức bậc không quá $n$ và $f(x)=p(x)+o\big((x-a)^n\big)$ thì $p=T_n$.

Sách giáo khoa cũng gọi $o(g)$ là vô cùng bé bậc cao hơn $g$. Nói bằng lời: $\varepsilon$ là phần mà Oliver nêu, còn $\delta$ là khoảng cách mà người sao chép đáp. Dấu $=$ ở đây chỉ đọc từ trái sang phải, nghĩa là "thuộc loại".

Ý của định lý Peano với $n=2$: gọi phần sai là $R=f-T_2$. Độ dốc $R'$ của nó chính là phần mà vạch dốc của $f'$ để sót lại, vậy nó là $o(h)$. Do đó trên quãng ngắn tới cây đinh, $|R'|$ nhiều nhất là $\varepsilon|h|$, và theo định lý giá trị trung bình, $|R|$ nhiều nhất là $\varepsilon|h|\cdot|h|$. Cũng theo cách ấy ta leo từ mỗi $n$ lên số kế tiếp.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nhỏ là nhỏ so với một thứ khác | Tay vịn trên tường nhà ga | Hỏi nó chiếm phần nào rồi hãy vứt |
| $o(h)$ là ván cược cho mọi phần | $100h^2$ vượt mái nhà, rồi chỉ còn một milimét | Biết gần cây đinh được bỏ gì |
| $o$ là tên một loại | Mũ trừ mũ | Cộng và nhân, nhưng không chia mảnh nọ cho mảnh kia |
| Vạch dốc chỉ để sót $o(h)$ | Phần sót teo dần | Nhận ra tiếp tuyến giữa mọi đường thẳng |
| Chỉ có một bản chép | Cái chuông trước giờ uống trà | Tìm $T_n$ mà không cần đạo hàm |

## Thử nghĩ xem

1. $5h^2+h^3$ thuộc về sọt nào, và $3h+h^2$ thuộc về sọt nào?
2. Tìm $T_2$ của $\frac{(1+x)^2}{1-x}$ với cây đinh tại $0$ mà không tính đạo hàm.
3. Oliver bảo: "Phần sai là $o(h)$, mà $h$ là một phần mười, vậy phần sai nhỏ hơn một phần trăm." Cậu sai ở đâu?

::: {.answers}
**Lời giải.** 1. $5h^2+h^3$ vào sọt $o(h)$, vì đem chia cho $h$ thì được $5h+h^2$, và số này dần về $0$. $3h+h^2$ luôn giữ một phần gần bằng $3$, nên thuộc về $O(h)$. 2. $(1+2x+x^2)(1+x+x^2)=1+3x+4x^2+o(x^2)$, vậy $T_2=1+3x+4x^2$. 3. Ký hiệu $o(h)$ không cho con số nào tại một khoảng cách riêng lẻ. Tại $h=0{,}1$, mảnh $100h^2$ bằng $1$, mà nó cũng là $o(h)$. Muốn có con số, cậu cần một lời hứa.
:::

## Ghi chú lịch sử

**Một ký hiệu nhặt được, một ký hiệu thêm vào.** Năm 1909, trong cuốn sách tra cứu về số nguyên tố, Edmund Landau viết rằng ông gặp ký hiệu $O$ lần đầu ở Paul Bachmann. Còn ký hiệu $o$ thì ông tự thêm vào. Trước đó ông dùng dấu ngoặc nhọn để chỉ cùng điều ấy. Ngày nay người ta thường gọi cả hai là ký hiệu Landau, và khoa học máy tính dùng chúng để nói thời gian chạy của một chương trình tăng nhanh tới đâu.

*Nguồn: E. Landau, "Handbuch der Lehre von der Verteilung der Primzahlen", tập 2, 1909; P. E. Black, "little-o notation", NIST Dictionary of Algorithms and Data Structures.*

**Một người nghe.** Landau là giáo sư ở Göttingen, sinh trong một gia đình Do Thái. Ngày 2 tháng 11 năm 1933, ông đến giờ lên lớp. Ngoài sảnh có chừng 80 đến 100 sinh viên, họ để ông đi qua. Trong giảng đường chỉ có một người ngồi. Những người khác đã bị những người gác cửa giữ lại bên ngoài. Ngày 7 tháng 2 năm 1934, ông phải nghỉ hưu, và từ đó ông chỉ còn giảng bài ở ngoài nước Đức.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Edmund Landau", MacTutor.*
