---
title: Lúc nào cũng được từ tám đến chín
form: 2
quote: "Thích thì tôi reo. Ai muốn biết rõ hơn thì nên tập uống trà nguội."
by: "Chiếc ấm đồng, quá tám giờ một chút"
---

Khách cứ hỏi mãi bao giờ ấm nước reo, đến nỗi bà chủ quán trà phải viết luôn câu trả lời lên bức tường phía trên bếp: LÚC NÀO CŨNG ĐƯỢC, TỪ TÁM ĐẾN CHÍN. Chiếc ấm bằng đồng, già hơn cả cái quán. Tối nào cũng vậy, đúng tám giờ ấm lên bếp. Có hôm bà chủ quán chưa tìm ra cái nắp thì ấm đã reo. Có hôm ấm vừa reo xong là đến tiếng cồng chín giờ. Bà để ý nhiều năm rồi, và chẳng thấy ấm ưa lúc nào hơn lúc nào. Ở thị trấn sương mù, không ai chê một câu trả lời như thế. Biết đến đâu, bà nói đúng đến đấy.

Tối hôm ấy có bốn mươi cái tách phải rửa, nên mọi người bày ra một cuộc cá. Ba vị khách, mỗi người được chọn mười phút trong giờ ấy. Ấm reo trúng mười phút của ai thì người đó được ngồi chơi, những người còn lại đi rửa tách.

Oliver chọn năm phút trước và năm phút sau tám rưỡi. Tám rưỡi là chính giữa giờ, mà bà chủ quán còn bảo cậu đó cũng là trung bình của tất cả các buổi tối. Cô bé Alice chọn từ 8 giờ 05 đến 8 giờ 15. Giáo sư Abel lễ phép hỏi mười phút của ông có nhất thiết phải liền nhau không. Không nhất thiết, thế là ông lấy năm mẩu, mỗi mẩu hai phút, rắc khắp cả giờ như rắc nho khô.

![Hình 1. Ba cách chọn mười phút từ tám đến chín giờ. Ai dễ thắng nhất?](figs/01-vi.svg)

## Sáu trăm buổi tối

Tối nào ấm reo lúc mấy giờ, bà chủ quán đều ghi vào sổ. Nếu mọi lúc đều như nhau thì cuốn sổ ấy trông ra sao? Cắt một giờ thành sáu phần, mỗi phần mười phút. Chẳng phần nào được ưu tiên, nên trong 600 buổi tối, mỗi phần được chừng 100. Sổ thật thì không gọn gàng đến thế. (Ở trang này, một chiếc máy tính đã làm ra cuốn sổ bằng số ngẫu nhiên, số khởi đầu là 3. Số khởi đầu khác sẽ ra cuốn sổ khác.)

| Mười phút kể từ | 8:00 | 8:10 | 8:20 | 8:30 | 8:40 | 8:50 |
|---|---:|---:|---:|---:|---:|---:|
| Nếu mọi lúc như nhau | 100 | 100 | 100 | 100 | 100 | 100 |
| Trong sổ | 88 | 103 | 103 | 103 | 106 | 97 |

Giờ hãy xem lại cuộc cá. Oliver có 10 trong 60 phút, Alice cũng thế. Còn giáo sư, mỗi mẩu của ông là 2 trong 60 phút. Các mẩu không chồng lên nhau nên cộng xác suất lại được, và năm lần $\frac2{60}$ cũng là $\frac{10}{60}$. Cả ba đều có xác suất $\frac16$, tức 100 trong 600 buổi tối. Dò trong sổ thì Oliver sẽ thắng 97 lần, Alice 96 lần, giáo sư 100 lần.

Thế còn trung bình thì dùng làm gì? Hãy coi 600 thời điểm là 600 quả cân nhỏ bằng nhau, đặt trên một thanh gỗ dài một giờ. Quả cân nằm rải khắp thanh, và thanh thăng bằng ở chính giữa. Chỗ ấy là trung bình, còn gọi là kỳ vọng. Nhưng chỗ một cái thanh thăng bằng không nhất thiết là chỗ có nhiều quả cân nhất.

![Hình 2. Sáu trăm buổi tối trong sổ, xem như những quả cân đặt trên một thanh gỗ. Thanh thăng bằng ở gần chính giữa, và không quãng nào dồn nhiều quả cân hơn hẳn quãng khác.](figs/02-vi.svg)

Điểm giữa có ích trong một trò khác. Giả sử phải nói đúng một thời điểm duy nhất, sai một phút thì mất một xu. Ai nói tám rưỡi thì sai từ 0 đến 30 phút, mức nào cũng như mức nào, trung bình sai 15 phút. Ai nói tám giờ thì sai từ 0 đến 60 phút, trung bình 30. Chơi trò này, chọn điểm giữa là khôn nhất. Ai dời điểm đoán khỏi chỗ giữa thì xa thêm hơn một nửa số thời điểm, mà chỉ gần lại chưa đến một nửa.

::: {.verse}
**Lời ấm nước**

| Ấm đồng ngồi giữa lửa hồng,
| Hỏi bao giờ hát, ấm không trả lời.
| "Giữa giờ chắc nhất, ai ơi,"
| Cậu kia nói thế, ngồi chơi chờ trà.
| Hôm qua tám rưỡi hát ca,
| Hôm kia bảy phút thế mà đã reo.
| Ấm rằng: "Phút chẳng giàu nghèo,
| Thăm chia mỗi phút, ta gieo một lần."
:::

## Phết bơ lên một giờ

Vẽ chuyện này thế nào đây? Không thể dựng một cái cột lên từng thời điểm. Một thời điểm không có chiều dài, nên xác suất để ấm reo đúng tám rưỡi, không lệch một li, là 0. Thời điểm nào cũng vậy, thế mà ấm vẫn reo vào một trong những thời điểm ấy. Cứ nghĩ đến bánh mì phết bơ: một điểm trên lát bánh thì không có bơ, còn một quãng, dù ngắn, vẫn có. Vì thế ta hỏi xác suất của một quãng.

Hãy lấy toàn bộ xác suất, tức là 1, đem phết đều lên cả giờ như phết bơ lên một lát bánh mì. Mọi lúc như nhau, nên chỗ nào bơ cũng dày bằng nhau. Dày bao nhiêu? Độ dày nhân với chiều dài phải bằng 1. Lát bánh dài 60 phút, vậy cứ mỗi phút bơ dày $\frac1{60}$. Độ dày này gọi là **mật độ**, và hàm cho biết mật độ ở từng chỗ là hàm mật độ. Xác suất của một quãng thời gian là lượng bơ nằm trên quãng ấy, tức một diện tích:

$$\text{từ 8:10 đến 8:25}\qquad 15\cdot\frac1{60}=\frac14.$$

Bà chủ quán còn một chiếc ấm con cho khách đi một mình. Ấm con reo vào một lúc nào đó trong mười lăm phút đầu, và ở đây cũng vậy, lúc nào cũng như lúc nào. Lần này hãy tính bằng giờ. Lát bánh của ấm đồng dài $1$ và dày $1$. Lát bánh nhỏ chỉ dài $0{,}25$, nên muốn chứa hết chỗ bơ thì phải phết dày $4$, vì $4\cdot0{,}25=1$. Vậy độ dày có thể vượt quá 1, còn xác suất thì không bao giờ.

![Hình 3. Cùng một lượng bơ trên hai lát bánh. Cả hai vẽ cùng một thang đo và tính bằng giờ. Chiều cao là độ dày, diện tích là xác suất. Hai diện tích đều bằng 1.](figs/03-vi.svg)

Một biến ngẫu nhiên có mật độ phẳng như thế trên quãng từ $a$ đến $b$ được gọi là có **phân phối đều** trên quãng ấy. Ta viết $X\sim\mathrm{Unif}(a;\ b)$, đọc là "X có phân phối đều từ a đến b". Mật độ bằng $\frac1{b-a}$ ở giữa $a$ và $b$, bằng $0$ ở bên ngoài. Nếu $X$ là số phút tính từ tám giờ thì $X\sim\mathrm{Unif}(0;\ 60)$, và với mọi quãng từ $c$ đến $d$ nằm trong giờ ấy thì

$$\mathbb P(c\le X\le d)=\frac{d-c}{60}.$$

Cũng có thể hỏi: đến lúc này thì xác suất ấm đã reo là bao nhiêu? Lúc tám giờ là 0, lúc tám giờ mười lăm là $\frac14$, lúc chín giờ là 1. Đường biểu diễn ấy, tức hàm phân phối đã gặp ở Chương 3, là một con dốc thẳng: sau $x$ phút nó ở mức $\frac x{60}$.

![Hình 4. Xác suất ấm đã reo rồi. Con dốc đi từ 0 lúc tám giờ lên 1 lúc chín giờ.](figs/04-vi.svg)

Ấm thường reo cách điểm giữa bao xa? Chương 4 đo điều này bằng bình phương các khoảng cách. Khoảng cách đi từ 0 đến 30 phút, mức nào cũng như mức nào. Trung bình của những bình phương như thế là bao nhiêu? Thử mười khoảng cách $0{,}5$, $1{,}5$, cứ thế đến $9{,}5$: trung bình các bình phương là $33{,}25$, gần bằng một phần ba của $10^2$. Chia càng mịn, kết quả càng sát một phần ba của bình phương lớn nhất. Vậy ở đây trung bình của các bình phương là $\frac13\cdot30^2=300$, và căn bậc hai của nó chừng $17{,}3$ phút. Đó là **độ lệch chuẩn**. Phân phối đều nào cũng có độ lệch chuẩn bằng chừng $0{,}29$ lần chiều dài.

## Vị khách ướt lúc tám rưỡi

Đúng tám rưỡi, cửa mở, một vị khách từ trong sương bước vào. Ông đặt cái mũ ướt lên bếp cho khô. Ấm vẫn chưa reo. Ông còn phải đợi bao lâu?

Trong 600 buổi tối, chừng 300 buổi đến tám rưỡi là đã xong: ấm reo rồi. Gạch những buổi ấy đi. Còn lại 300 buổi, và chúng vẫn nằm nguyên chỗ cũ, rải đều trên nửa giờ sau. Vậy với ông khách, những lúc còn lại vẫn như nhau, và thời gian ông đợi có phân phối đều từ 0 đến 30 phút. Có điều lát bánh đã ngắn đi. Mười phút tới vẫn có 100 buổi tối như trước, nhưng bây giờ là 100 trên 300.

| Ấm vẫn im lúc | Còn lại trong 600 buổi | Reo trong mười phút tới | Còn đợi trung bình |
|---|---:|---:|---:|
| 8:00 | 600 | 1/6 | 30 phút |
| 8:20 | 400 | 1/4 | 20 phút |
| 8:30 | 300 | 1/3 | 15 phút |
| 8:40 | 200 | 1/2 | 10 phút |
| 8:50 | 100 | 1 | 5 phút |

Trong sổ, đến tám rưỡi còn lại 306 buổi tối, và trong số ấy có 103 buổi ấm reo trong mười phút tiếp theo. Chừng một phần ba.

![Hình 5. Những buổi tối mà đến tám rưỡi ấm vẫn im. Chúng nằm nguyên chỗ cũ, chỉ là còn ít đi.](figs/05-vi.svg)

Vậy là chiếc ấm này có nhớ, theo kiểu của nó. Mỗi phút im lặng đều được tính, vì tiếng cồng chín giờ không chịu lùi lại.

## Kéo giãn, dời chỗ, bình phương

Nếu dời mọi thời điểm đi cùng một khoảng, hoặc nhân tất cả với cùng một số, thì những quãng dài bằng nhau vẫn dài bằng nhau, và quãng nào cũng giữ xác suất của mình. Cho nên chỉ cần một số ngẫu nhiên $U$ phân phối đều từ 0 đến 1 là đủ cho mọi lát bánh: $a+(b-a)U$ phân phối đều từ $a$ đến $b$. Với ấm nước thì đó là $60\,U$.

Chiếc bánh mật ong lại khác. Bánh hình vuông, cạnh dài từ 0 đến 10 xentimét, độ dài nào cũng như độ dài nào, tùy hôm ấy mật nhiều hay ít. Vậy chiếc to nhất rộng 100 cm². Oliver suy ra rằng các diện tích từ 0 đến 100 cũng như nhau cả, và bốn lần mới có một lần cậu bị chiếc bánh dưới 25 cm².

Nhưng bánh nhỏ hơn 25 cm² khi cạnh ngắn hơn 5 cm, mà chuyện này cứ hai lần lại có một.

| Cạnh | Diện tích | Xác suất |
|---|---|---:|
| 0 đến 5 cm | 0 đến 25 cm² | 0,50 |
| 5 đến 7,07 cm | 25 đến 50 cm² | 0,21 |
| 7,07 đến 8,66 cm | 50 đến 75 cm² | 0,16 |
| 8,66 đến 10 cm | 75 đến 100 cm² | 0,13 |

Cạnh từ 1 lên 2 thì diện tích thêm 3, cạnh từ 9 lên 10 thì diện tích thêm 19. Vì thế các diện tích nhỏ chen chúc nhau, còn các diện tích lớn đứng thưa ra. Diện tích trung bình là 33,3 chứ không phải 50, lại đúng một phần ba của chiếc bánh to nhất.

![Hình 6. Mười chiếc bánh có cạnh từ 1 đến 10 xentimét. Các cạnh cách đều nhau, các diện tích thì không.](figs/06-vi.svg)

Trên một đường thẳng không có điểm cuối thì không thể có phân phối đều. "Thư của bạn sẽ đến vào một ngày nào đó, kể từ ngày mai, ngày nào cũng như ngày nào," người đưa thư có lần nói thế, và ông tưởng đấy chỉ là một giờ dài hơn mà thôi. Hãy cho mỗi ngày xác suất $\frac1{1000}$. Khi ấy riêng 1001 ngày đầu cộng lại đã quá 1. Lấy một số dương khác thì cộng đủ nhiều ngày cũng vướng như vậy. Còn cho mỗi ngày xác suất 0 thì tất cả các ngày cộng lại vẫn là 0, và thư chẳng bao giờ đến.

## Gặp ở đâu

| Cái gì | Từ đâu đến đâu | Vì sao mọi giá trị như nhau |
|---|---|---|
| Sai số của chiếc cân chỉ báo số gam nguyên | $-0{,}5$ đến $0{,}5$ gam | Vật nặng không biết vạch chia nằm ở đâu |
| Thời gian đợi tàu điện, cứ đúng mười phút một chuyến | 0 đến 10 phút | Người đợi không xem giờ tàu |
| Hướng của cái chai quay trên sàn | 0 đến 360 độ | Sàn phẳng |

Ở mỗi hàng, cột cuối là một điều ta giả định. Ai xem giờ tàu trước khi đi thì thời gian đợi không còn phân phối đều nữa, và trên cái sàn nghiêng, cái chai có hướng ưa thích của nó.

## Con đường đã đi

![Hình 7. Từ dòng chữ trên tường đến số U.](figs/07-vi.svg)

::: {.verse}
**Một giờ của ấm nước**

| Mười phút liền một mạch,
| Mười phút cắt vụn ra,
| Đều là một phần sáu,
| Dù gần hay dù xa.
|
| Tám rưỡi, ấm còn im.
| Nửa đầu coi như bỏ.
| Bơ phết lại cho dày
| Trên nửa giờ còn đó.
|
| Kéo dài hay dời chỗ
| Vẫn đều đặn như nhau.
| Bình phương lên thì khác:
| Đám số dồn về đầu.
:::

Ấm reo lúc 8 giờ 33. Oliver được ngồi chơi, và cậu bảo cậu biết trước rồi, nhờ cái trung bình. Lý lẽ sai mà vẫn thắng, cứ sáu tối thì có một tối như thế. Alice rửa, giáo sư lau khô.

Từ chỗ chậu rửa nhìn ra, thấy ngọn đèn treo trên cửa quán. Đèn cháy đã tròn một năm, và chẳng ai dặn đèn điều gì về chín giờ. Đợi một thứ không có tiếng cồng nào báo hết giờ thì phải đợi bao lâu?

## Bí mật toán học

> **Phân phối đều:** $X\sim\mathrm{Unif}(a;\ b)$ với $a < b$ có mật độ bằng $\frac1{b-a}$ từ $a$ đến $b$ và bằng $0$ ở bên ngoài. Với $a\le c\le d\le b$ thì $\mathbb P(c\le X\le d)=\frac{d-c}{b-a}$.
>
> **Kỳ vọng và phương sai:** $\mathbb E[X]=\frac{a+b}2$ và $\operatorname{Var}(X)=\frac{(b-a)^2}{12}$. Độ lệch chuẩn là $\frac{b-a}{\sqrt{12}}\approx0{,}29\,(b-a)$.
>
> **Nếu trước $c$ chưa có gì xảy ra:** biết rằng $X>c$, với $a\le c < b$, thì $X$ có phân phối đều từ $c$ đến $b$.
>
> **Một số dùng cho tất cả:** nếu $U\sim\mathrm{Unif}(0;\ 1)$ thì $a+(b-a)U\sim\mathrm{Unif}(a;\ b)$. Nhưng $\mathbb P(U^2\le y)=\sqrt y$ với $0\le y\le1$, nên $U^2$ không có phân phối đều.

Đọc $\mathbb E[X]$ là "kỳ vọng của X", $\operatorname{Var}(X)$ là "phương sai của X". Phương sai là trung bình của bình phương khoảng cách đến kỳ vọng. Khoảng cách lớn nhất bằng nửa chiều dài, nên phương sai là $\frac13\bigl(\frac{b-a}2\bigr)^2$, và số 12 trong khung từ đó mà ra. Hai đầu $a$ và $b$ có tính vào hay không cũng được, vì một điểm riêng lẻ có xác suất 0.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mọi lúc như nhau | Mười phút liền một mạch hay rắc như nho khô | Đo chiều dài là ra xác suất |
| Mật độ | Bơ phết trên lát bánh mì | Phân biệt độ dày với xác suất |
| Kỳ vọng | Thanh gỗ thăng bằng ở giữa | Đoán một thời điểm sao cho sai ít |
| Phần còn lại vẫn đều | Vị khách ướt lúc tám rưỡi | Tính lại khi đã đợi một lúc và biết giờ chót |
| $a+(b-a)U$ | Một lát bánh kéo giãn rồi dời chỗ | Từ một số làm ra mọi số phân phối đều |
| $U^2$ không còn đều | Những chiếc bánh mật ong nhỏ chen chúc | Cẩn thận với những phép biến đổi cong |

## Thử nghĩ xem

1. Có người chọn mười phút từ 8:55 đến 9:05. Xác suất thắng cuộc là bao nhiêu?
2. Bà chủ quán bảo rằng ấm đã reo trước tám rưỡi, nhưng không nói lúc nào. Xác suất ấm reo trúng mười phút của Alice, từ 8:05 đến 8:15, là bao nhiêu?
3. Một chiếc bánh tròn có bán kính phân phối đều từ 0 đến 10 xentimét. Bao nhiêu phần trăm số lần bánh nhỏ hơn một phần tư chiếc to nhất?

::: {.answers}
**Lời giải.** 1. Là $\frac5{60}$, tức một phần mười hai. Sau chín giờ không còn bơ nữa. 2. Là $\frac{10}{30}$, tức một phần ba. Quy tắc cũ dùng được cả từ phía bên kia: những buổi tối còn lại rải đều trên nửa giờ đầu. 3. Năm mươi phần trăm. Diện tích tỉ lệ với bình phương bán kính, nên một phần tư diện tích ứng với một nửa bán kính, giống như chiếc bánh vuông.
:::

## Ghi chú lịch sử

**Một chỉ số chỉ biết hao đi.** Khoảng năm 1982, sở giao dịch chứng khoán Vancouver lập một chỉ số mới, bắt đầu từ $1000{,}000$. Cứ sau mỗi giao dịch, chỉ số lại được tính lại. Hai mươi hai tháng sau nó còn $520$, trong khi giá trị đúng là $1098{,}892$. Lý do là các chữ số sau hàng thứ ba của phần thập phân bị cắt bỏ thay vì làm tròn. Làm tròn thì sai số nằm về cả hai phía của số 0. Cắt bỏ thì sai số nằm từ 0 đến $0{,}001$, lúc nào cũng về một phía. Nếu sai số ấy phân phối đều, mỗi bước mất trung bình $0{,}0005$, và theo phép tính của chúng tôi, phải chừng 1,2 triệu bước mới mất nhiều đến thế.

*Nguồn: "Disasters due to rounding error", trang của T. Arbogast ở Đại học Texas tại Austin, dẫn báo The Wall Street Journal ngày 8 tháng 11 năm 1983.*

**Chữ "đều".** Trong một giáo trình năm 1937, James Victor Uspensky gọi một phân phối là đều "nếu xác suất gắn với hai khoảng bằng nhau thì bằng nhau". Đó chính là cuộc cá trong câu chuyện này. Trước đó người ta hay nói "phân phối chữ nhật", theo hình dáng của đường biểu diễn.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục "uniform distribution", MacTutor.*
