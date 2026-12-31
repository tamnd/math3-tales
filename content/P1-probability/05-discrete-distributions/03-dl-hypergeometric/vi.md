---
title: Thăm rút rồi không trả lại
form: 2
quote: "Tôi đi sau cùng, suốt buổi chỉ nhìn thấy lưng áo người đi trước. Đám rước năm nay đẹp lắm."
by: "Người giữ tay cầm thứ bảy"
---

Mỗi năm một lần, vương miện được đi dạo khắp thị trấn. Kiệu của vương miện nhỏ thôi, có bảy tay cầm, mỗi bên ba chiếc và phía sau một chiếc. Bảy người khiêng kiệu được rút thăm từ chiếc bình lớn có 500 lá. Lần này bà thư ký giữ bình không thả lá nào trở lại. Bà khuấy, rút hết lá này đến lá khác, giữ cả trong một bàn tay cho đủ bảy, rồi xếp chúng thành một hàng trên bàn. Lá đầu nhận tay cầm thứ nhất, cứ thế cho đến lá thứ bảy. Không ai bị rút hai lần, vì chẳng ai đi được ở hai chỗ cùng lúc.

Trước khi rút, mỗi phố được treo đèn hoặc cờ của mình lên một tay cầm. Nếu người giữ tay cầm ấy là người của phố thì sau đám rước cả phố được ăn súp miễn phí.

Phố Đèn Lồng có mười lá thăm trong bình, và có hai vị quân sư.

"Chọn tay cầm thứ nhất," Oliver nói. "Lúc đó cả mười lá của ta còn nguyên trong bình. Đến lượt thứ bảy thì biết còn lại mấy lá?"

"Chọn tay cầm thứ bảy," Alice nói. "Lúc đó sáu lá đã ra khỏi bình, mà phần nhiều là của người lạ. Bớt được bao nhiêu người chắn lối."

Ai cũng tin chắc là mình đúng, và hai bạn đem việc rửa bát ra đánh cuộc. Để giữ hòa khí, phố treo hẳn hai chiếc đèn, một chiếc ở tay cầm đầu, một chiếc ở tay cầm cuối. Bà thư ký ngắm hai chiếc đèn. Lúc ấy chưa đến bữa trưa, nên bà chỉ đi lấy chén trà.

![Hình 1. Chiếc kiệu nhìn từ trên xuống. Phố Đèn Lồng đã treo một chiếc đèn ở tay cầm 1 và một chiếc ở tay cầm 7.](figs/01-vi.svg)

## Chiếc chén có tám lá thăm

Lần này trong chén có tám lá. Ba lá có hình đèn lồng, năm lá là của người lạ. Ta rút hai lá, không trả lại lá nào. Được mấy chiếc đèn?

Nếu chỉ cần biết số đèn thì thứ tự trong tay không quan trọng. Hai lá khác nhau bất kỳ là một nắm thăm có thể xảy ra. Lá đầu có 8 cách chọn, lá sau có 7 cách, tất cả là 56 hàng hai lá, và mỗi nắm bị đếm theo cả hai thứ tự. Vậy có 28 nắm. Chén đã khuấy kỹ, không ai nhìn vào, nên ta cho cả 28 nắm cùng một trọng số. Mô hình là như thế.

Bây giờ thì đếm. Muốn nắm thăm có đúng một chiếc đèn, ta chọn một trong 3 lá có đèn và một trong 5 lá của người lạ, được 15 cách.

| Số đèn trong tay | Số cách chọn lá có đèn | Số cách chọn lá người lạ | Số nắm |
|---:|---:|---:|---:|
| 0 | 1 | 10 | 10 |
| 1 | 3 | 5 | 15 |
| 2 | 3 | 1 | 3 |
| **Tổng** | | | **28** |

![Hình 2. Hai mươi tám nắm, mỗi nắm hai lá. Mỗi ô vuông là một nắm, màu của ô cho biết số đèn.](figs/02-vi.svg)

Với chiếc bình nào cũng làm như vậy. Giả sử trong bình có $N$ lá, $K$ lá có đèn, và bàn tay lấy ra $n$ lá. Gọi $X$ là số đèn trong tay, ta có

$$\mathbb{P}(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}$$

Đó là **phân phối siêu bội**, còn gọi là phân phối siêu hình học, ký hiệu $\operatorname{Hyp}(N,K,n)$. Cái tên nghe to tát hơn ý tưởng. Ở phân phối hình học, dòng sau bằng dòng trước nhân với một số cố định. Ở đây cũng có một số nhân, nhưng cứ sang dòng khác là số ấy lại đổi.

Với bảy người khiêng kiệu, ta thay vào các số 500, 10 và 7:

| Số người của phố Đèn Lồng | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Xác suất | 0,8674 | 0,1254 | 0,0070 | 0,0002 |

Cứ 1000 đám rước như vậy thì khoảng 867 lần cả phố chỉ đứng bên đường mà vẫy tay.

## Thứ nhất hay thứ bảy?

Với cuộc đánh cuộc thì thứ tự lại quan trọng, nên ta trở về 56 hàng hai lá của chén trà. Hàng nào cũng có cùng một trọng số.

| | Lá thứ hai có đèn | Lá thứ hai của người lạ | Tổng |
|---|---:|---:|---:|
| Lá đầu có đèn | $3\cdot2=6$ | $3\cdot5=15$ | 21 |
| Lá đầu của người lạ | $5\cdot3=15$ | $5\cdot4=20$ | 35 |
| **Tổng** | **21** | **35** | **56** |

Lá đầu có đèn trong 21 hàng, và lá thứ hai cũng vậy. Cả hai lần xác suất đều là $\frac{21}{56}=\frac38$. Trong bảng ta thấy được nỗi lo của Oliver: sau một lá có đèn, chỉ còn 2 lá có đèn trong 7 lá. Hy vọng của Alice cũng ở đó: sau một lá của người lạ, vẫn còn 3 lá có đèn trong 7 lá. Trường hợp may và trường hợp rủi bù trừ nhau vừa khít.

![Hình 3. Năm mươi sáu hàng hai lá. Bên trái, màu cam là lá đầu có đèn. Bên phải, màu cam là lá thứ hai có đèn. Ô trống là chỗ phải rút một lá hai lần.](figs/03-vi.svg)

Không đếm ta cũng thấy được điều này. Lấy tất cả các hàng bảy lá có thể có, rồi trong mỗi hàng cho lá đầu và lá thứ bảy đổi chỗ. Hàng nào cũng biến thành một hàng khác, không mất hàng nào. Vậy số hàng có đèn ở cuối đúng bằng số hàng có đèn ở đầu. Với chiếc bình lớn, tay cầm nào cũng có xác suất $\frac{10}{500}=\frac1{50}$, từ chiếc đầu đến chiếc cuối.

Điều đó đúng chừng nào chưa ai nhìn thấy gì. Nếu lá đầu đã nằm trên bàn và có hình đèn, thì xác suất cho tay cầm thứ hai chỉ còn $\frac9{499}$. Các chỗ đều như nhau, nhưng không độc lập với nhau.

::: {.verse}
**Tay cầm thứ bảy**

| Người đầu khoe lúc bình đầy,
| Người sau mong đến lượt này bình vơi.
| Đảo hàng từ ngược thành xuôi,
| Số hàng vẫn thế, đèn soi chỗ nào?
:::

## Trung bình không bận tâm

Trung bình phố Đèn Lồng góp được bao nhiêu người khiêng kiệu? Mỗi tay cầm về phố với xác suất $\frac1{50}$, nên mỗi tay cầm góp trung bình $\frac1{50}$, và bảy tay cầm cộng lại là $\frac7{50}=0{,}14$. Nhưng các tay cầm không độc lập. Vậy có được phép cộng không? Được. Trung bình của một tổng bằng tổng các trung bình, dù các phần có ảnh hưởng đến nhau hay không. Thử lại với chén trà: hai chỗ, mỗi chỗ $\frac38$, cộng lại là $\frac34$. Còn theo bảng đầu tiên, 28 nắm thăm có $15\cdot1+3\cdot2=21$ chiếc đèn, chia ra mỗi nắm cũng $\frac34$.

Vậy trung bình là $n\frac KN$, y hệt như khi lá nào cũng được thả lại. Thế thì hai cách rút chẳng khác gì nhau sao? Hãy so chúng trên chiếc chén.

| Số đèn trong hai lần rút | 0 | 1 | 2 | Trung bình | Phương sai |
|---|---:|---:|---:|---:|---:|
| Thăm được thả lại | 0,391 | 0,469 | 0,141 | 0,75 | 0,469 |
| Thăm nằm lại bên ngoài | 0,357 | 0,536 | 0,107 | 0,75 | 0,402 |

Khi thăm nằm lại bên ngoài, phần giữa được thêm, còn hai đầu bớt đi. Một chiếc đèn đã ở trong tay thì trong chén thiếu mất một chiếc, nên khó gặp thêm chiếc nữa. Một lá của người lạ đã ở trong tay thì lại dễ gặp đèn hơn. Các lần rút tự bù cho nhau, và số đèn ở gần trung bình hơn.

![Hình 4. Hai lần rút từ chén trà. Cột đậm là khi thăm nằm lại bên ngoài.](figs/04-vi.svg)

Gần hơn bao nhiêu? Có một mẹo để tìm ra mà gần như không phải tính. Đặt $p=\frac KN$. Riêng một lần rút có phương sai $p(1-p)$, và khi thăm được thả lại thì chúng chỉ việc cộng thành $np(1-p)$. Khi thăm nằm lại bên ngoài, mỗi cặp chỗ góp thêm một số hạng, vì hai chỗ ấy ảnh hưởng đến nhau. Các chỗ đổi được cho nhau, nên cặp nào cũng góp cùng một số $c$, dù ta rút bao nhiêu lá đi nữa. Có $n(n-1)$ cặp, nếu mỗi cặp được đếm theo cả hai thứ tự:

$$\operatorname{Var}(X)=np(1-p)+n(n-1)\,c$$

Số $c$ bằng bao nhiêu? Cứ cho bàn tay lấy cả bình, $n=N$. Khi ấy trong tay chắc chắn có đủ $K$ chiếc đèn, mà một con số đã chắc chắn thì có phương sai 0. Vậy $p(1-p)+(N-1)c=0$, và từ đó ta biết $c$. Thay vào, ta được

$$\operatorname{Var}(X)=np(1-p)\,\frac{N-n}{N-1}$$

Với chén trà, thừa số cuối là $\frac{8-2}{8-1}=\frac67$, và đúng là $\frac67\cdot0{,}469\approx0{,}402$.

![Hình 5. Phương sai của số đèn khi rút từ một đến tám lá trong chén. Nếu thăm nằm lại bên ngoài, phương sai trở về 0 khi chén đã hết thăm.](figs/05-vi.svg)

## Một thìa súp

Với bảy người khiêng kiệu, thừa số ấy là $\frac{493}{499}\approx0{,}988$, bỏ qua cũng chẳng sao. Thêm bớt sáu lá thì một chiếc bình 500 lá không hề hấn gì, và qua mỗi lần rút xác suất hầu như không đổi. Phân phối nhị thức, vốn coi như thăm được thả lại, cho một bảng gần như y hệt:

![Hình 6. Bảy người khiêng kiệu, một lần với phân phối đúng, một lần với phân phối nhị thức, coi như lá nào cũng được thả lại.](figs/06-vi.svg)

Vì thế, khi bàn tay chỉ lấy một phần nhỏ của chiếc bình, người ta hay dùng phân phối nhị thức cho đơn giản. Nếu bình to dần lên mà tỉ lệ đèn và số lá rút vẫn giữ nguyên, chỗ khác biệt sẽ tan biến.

Từ đây suy ra một điều mà ít người tin ngay. Giả sử ta muốn biết bao nhiêu phần dân thị trấn thích cho nho khô vào súp, và sự thật là một nửa. Ta rút thăm chọn ra một số người, như đã chọn người khiêng kiệu, rồi hỏi họ. Tỉ lệ trong mẫu ấy có một độ lệch chuẩn, tính được bằng công thức trên.

| Số dân của thị trấn | Độ lệch chuẩn khi hỏi 100 người | Độ lệch chuẩn khi hỏi 400 người |
|---:|---:|---:|
| 500 | 0,0448 | 0,0112 |
| 5000 | 0,0495 | 0,0240 |
| 5 000 000 | 0,0500 | 0,0250 |

Từ dòng hai xuống dòng ba, thị trấn đông lên một nghìn lần mà các con số hầu như đứng yên. Còn ai hỏi 400 người thay vì 100 thì sai số giảm một nửa, có khi hơn. Điều quyết định là số người được hỏi, chứ không phải họ chiếm bao nhiêu phần thị trấn. Chỉ khi hỏi một phần lớn thị trấn, như 400 trong 500 người, thì số dân ít mới giúp được ta.

![Hình 7. Một độ lệch chuẩn về hai phía của một nửa, cho ba thị trấn và hai cỡ mẫu.](figs/07-vi.svg)

Tất cả những điều này cần một chiếc bình được khuấy kỹ. Nếu phố đến sau cùng thả thăm lên trên cùng mà không ai khuấy, thì nắm thăm chỉ gồm những lá nằm trên, và mọi công thức trong truyện này đều vô dụng.

Đám rước rất trang nghiêm. Cả hai chiếc đèn đều trượt: tay cầm thứ nhất thuộc về một ông đưa thư đã nghỉ hưu, tay cầm thứ bảy về tay một bà rất cao ở phố Cầu. Nhưng tay cầm thứ tư, nơi chẳng ai treo đèn, lại do một cô gái phố Đèn Lồng giữ. Trên chiếc đệm dưới vương miện, mèo Euclid nằm ngủ ngon lành, làm cả bảy người toát mồ hôi. Alice và Oliver cùng nhau rửa bát. Sau đó là món súp, và bác đầu bếp nếm thử, chỉ một thìa từ chiếc nồi to tướng.

## Con đường đã đi

![Hình 8. Các bước của truyện này, từ nắm thăm đến thìa súp.](figs/08-vi.svg)

::: {.verse}
**Chiếc thìa**

| Nồi con vừa đủ cả nhà,
| Nồi to đãi khách gần xa một chiều.
| Khuấy sao cho muối tan đều,
| Nồi nào cũng nếm bấy nhiêu: một thìa.
:::

Trên đường về, bà thư ký có vẻ vội. Dân thị trấn hay viết thư cho vua, và sáng nào thư cũng đến. Mỗi người trong số 500 người ấy rất ít khi viết, và viết rồi cũng chẳng kể cho ai. Mỗi bức thư bà treo lên một cái móc riêng, và bà muốn biết mình cần bao nhiêu cái móc. Bà phải biết rõ cả 500 người, hay chỉ cần một con số?

## Bí mật toán học

> **Phân phối siêu bội.** Trong bình có $N$ lá thăm, $K$ lá được đánh dấu. Ta rút $n$ lá, không trả lại lá nào. Mọi tập hợp gồm $n$ lá có cùng xác suất. Số lá được đánh dấu $X$ trong tay có phân phối $\operatorname{Hyp}(N,K,n)$. Với $k=0,1,\dots,n$
>
> $$\mathbb{P}(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}$$
>
> **Chỗ nào cũng như nhau.** Ở mỗi thứ tự cố định của lượt rút, lá thăm được đánh dấu với xác suất $p=\dfrac KN$.
>
> **Kỳ vọng và phương sai.** Với $N\ge2$
>
> $$\mathbb{E}[X]=np,\qquad \operatorname{Var}(X)=np(1-p)\,\frac{N-n}{N-1}$$
>
> **Bình lớn.** Giữ $n$ và $k$ cố định, cho $N$ tăng sao cho $\dfrac KN$ tiến tới $p$. Khi đó $\mathbb{P}(X=k)$ tiến tới xác suất nhị thức $\binom nk p^k(1-p)^{n-k}$.

Cách đọc các ký hiệu: $\binom Nn$ là số nắm $n$ lá lấy từ $N$ lá, và $\binom ab=0$ nếu $b$ lớn hơn $a$, vì chẳng ai lấy được năm lá từ ba lá. Câu về bình lớn ở đây ta tạm tin. Người ta viết xác suất ấy thành tích của $n$ phân số, mỗi phân số tiến tới $p$ hoặc $1-p$. Cuốn cẩm nang làm việc đó từng dòng một.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân phối siêu bội | Bốc một nắm từ chén, không trả lại lá nào | Đếm số lá được đánh dấu trong một mẫu |
| Chỗ nào cũng như nhau | Trong mỗi hàng, đổi chỗ lá đầu và lá thứ bảy | Khỏi tranh nhau tay cầm thứ nhất |
| Trung bình không bận tâm | Bảy tay cầm, mỗi chiếc $\frac1{50}$ | Cộng các trung bình mà không cần độc lập |
| Thừa số $\frac{N-n}{N-1}$ | Cả bình nằm trong tay thì chẳng còn gì ngẫu nhiên | Biết khi nào rút không trả lại cho số gần trung bình hơn |
| Chiếc thìa và cái nồi | Nồi nhỏ, nồi to, vẫn chiếc thìa ấy | Nhớ rằng cỡ của mẫu mới quyết định |

## Thử nghĩ xem

1. Có 6 phụ nữ và 4 đàn ông, rút thăm chọn ra một nhóm 4 người. Xác suất để nhóm có đúng 2 phụ nữ là bao nhiêu, và trung bình trong nhóm có mấy phụ nữ?
2. Có người rút hết cả 500 lá của chiếc bình lớn và xếp thành một hàng. Xác suất để lá cuối cùng là của phố Đèn Lồng là bao nhiêu?
3. Lớp có 30 học sinh, cô giáo rút thăm 10 em để hỏi về chuyến đi chơi sắp tới. So với cách rút mà mỗi em có thể bị rút nhiều lần, phương sai của số câu trả lời "có" nhỏ hơn theo thừa số nào?

::: {.answers}
**Lời giải.** 1. Có $\binom{10}4=210$ nhóm, trong đó $\binom62\binom42=15\cdot6=90$ nhóm có hai phụ nữ. Xác suất là $\frac{90}{210}=\frac37$, còn trung bình là $4\cdot\frac6{10}=2{,}4$. 2. Vẫn là $\frac{10}{500}=\frac1{50}$. Chỗ nào cũng như nhau, chỗ cuối cùng cũng không ngoại lệ. 3. Theo thừa số $\frac{30-10}{30-1}=\frac{20}{29}\approx0{,}69$, tức là phương sai giảm gần một phần ba.
:::

## Ghi chú lịch sử

**Chủ tịch một ngày.** Cuốn sách của Aristotle về hiến pháp Athens có tả một chức vụ được trao bằng cách rút thăm. Chức ấy kéo dài một đêm và một ngày, và không ai được giữ hai lần. Người giữ chức cầm chìa khóa các đền thờ cất kho báu và giấy tờ của nhà nước, cùng con dấu công. Hội đồng Athens có năm trăm thành viên, mười bộ tộc mỗi bộ tộc năm mươi người. Năm mươi người của một bộ tộc cùng trực trong 35 hoặc 36 ngày, và vị chủ tịch được chọn trong số họ. Vì vậy trong mỗi kỳ trực có ít nhất mười bốn người trong năm mươi người ấy không bao giờ được cầm chìa khóa.

*Nguồn: Aristotle, "The Athenian Constitution", phần 43 và 44, bản dịch tiếng Anh của F. G. Kenyon, The Internet Classics Archive.*

**Tám tách trà.** Năm 1935, nhà thống kê Ronald Fisher mở đầu một chương sách bằng câu chuyện một quý bà nói rằng chỉ cần nếm là bà biết sữa hay trà được rót vào tách trước. Người ta đưa bà tám tách theo thứ tự ngẫu nhiên, mỗi loại bốn tách, và bà biết có bốn. Có 70 cách chọn bốn tách từ tám tách. Nếu bà chỉ đoán mò thì số tách chọn đúng có phân phối $\operatorname{Hyp}(8,4,4)$. Đúng cả bốn chỉ có một trong 70 trường hợp, đúng ba có 16 trong 70. Fisher chấp nhận kết quả đúng cả bốn, chứ không chấp nhận đúng ba.

*Nguồn: R. A. Fisher, "The Design of Experiments", chương II, Oliver and Boyd, Edinburgh, in lần đầu năm 1935.*
