---
title: Chiếc hộp không nhớ thứ tự
form: 2
quote: "Tôi mất tích từ sáng thứ Hai. Chính bản danh sách báo cho tôi biết."
by: "Chiếc thìa bạc, nói vọng ra từ trong hộp"
---

Ngôi nhà đang dọn đi. Cửa sổ nào cũng mở toang, hộp nằm la liệt trên cỏ, còn trên nóc là cái vali mà ngôi nhà định tự mang. Ở nước khác thì người dọn đi, nhà ở lại. Ở Vương quốc Tại sao, nhà cũng đi luôn. Tối thứ Bảy, xe tải chở các hộp đi trước, ngôi nhà trống đứng dậy đi bộ theo sau. Thế nên mọi thứ phải vào hộp trước tối thứ Sáu, vì chẳng ngôi nhà nào thích vừa đi vừa nghe bếp mình kêu loảng xoảng.

Người lo việc đóng gói là bà Quonna. Mỗi bên tai bà giắt một cây bút chì, tay cầm bản hợp đồng dài bằng cái khăn tắm, ai bước qua cửa cũng được nghe bà đọc. Alice, Oliver và giáo sư Abel vừa vào đến bếp thì bà đọc xong điều 1. Oliver được phát một tờ giấy để ghi xem trong hộp đồ bếp có những gì.

Cậu ghi sáu dòng: ấm đun nước, thìa, cuộn dây, vịt gỗ, nến, thìa. (Con vịt bằng gỗ nên không có ý kiến gì về chuyện dọn nhà. Cái thìa là cái cuối cùng trong nhà, giữ lại để uống trà. Những cái khác đã nằm ngoài bãi cỏ cả rồi.) Rồi cho chắc, cậu đếm đồ trong hộp. Có năm món.

"Có người lấy mất một cái thìa rồi," Oliver nói.

Cậu tìm trong lò nướng, tìm trong thùng bột mì, rồi xin lỗi một câu và tìm cả dưới chân giáo sư. Tìm đến lúc trà nguội ngắt. Vậy bếp nhà này mất mấy cái thìa?

![Hình 1. Danh sách của Oliver có sáu dòng. Trong hộp có năm món.](figs/01-vi.svg)

## Câu hỏi duy nhất

Chẳng mất cái nào. Oliver ghi chiếc thìa, có người gọi ra giữ hộ cánh cửa, cậu quay lại và ghi chiếc thìa. Bút chì làm được việc ấy, nhưng bút chì không làm ra thêm được cái thìa nào.

Alice để mặc tờ giấy đó và đi thẳng đến chiếc hộp. Bà Quonna đứng cạnh hộp, gõ gõ vào điều 1: "Với một chiếc hộp, chỉ được hỏi một câu: cái này có trong hộp không?"

| Người ta hỏi | Hộp trả lời |
|---|---|
| Thìa có trong hộp không? | Có |
| Vịt gỗ có trong hộp không? | Có |
| Ấm trà có trong hộp không? | Không |
| Món nào vào trước? | Hộp im lặng. Đó không phải câu hỏi dành cho hộp |
| Thìa có trong hộp mấy lần? | Hộp im lặng. Thìa có trong hộp, chỉ biết thế |

![Hình 2. Với mỗi vật, hộp đáp có hoặc không. Ngoài ra hộp không đáp câu nào khác.](figs/02-vi.svg)

Trong toán học, một chiếc hộp như thế gọi là **tập hợp**. Hộp này không cần làm bằng bìa. Đáng kể chỉ có các câu trả lời: hỏi vật nào cũng được một tiếng có hoặc một tiếng không. Những vật được đáp là có gọi là **phần tử** của tập hợp. Alice đặt tên hộp đồ bếp là $A$, rồi viết các món vào giữa hai dấu ngoặc nhọn. Hai dấu ấy là hai vách hộp:

$$A=\{\text{ấm đun nước},\ \text{thìa},\ \text{cuộn dây},\ \text{vịt gỗ},\ \text{nến}\}$$

"Thìa là phần tử của $A$" viết là $\text{thìa}\in A$, đọc là "thìa thuộc $A$". "Ấm trà không phải là phần tử của $A$" viết là $\text{ấm trà}\notin A$.

Như vậy danh sách và chiếc hộp là hai thứ khác nhau. Danh sách có dòng đầu, dòng cuối, và có thể nhắc một món hai lần. Hộp thì không biết gì về những chuyện ấy. Alice cũng viết một bản, chỉ có năm dòng. Giáo sư Abel viết bản thứ ba, xếp theo bảng chữ cái, để lúc nào cần thì tìm ra con vịt cho nhanh. Khi nào hai danh sách nói về cùng một hộp? Khi và chỉ khi món nào có trong bản này cũng có trong bản kia, và ngược lại. Cả ba bản đều qua được phép thử này. Dòng thứ sáu của Oliver vẫn đúng, chỉ là không ai cần đến.

![Hình 3. Ba danh sách, một chiếc hộp. Đổi thứ tự hay ghi thìa hai lần, hộp vẫn thế.](figs/03-vi.svg)

Số phần tử của $A$ viết là $|A|$. Ở đây $|A|=5$, vì ta đếm đồ vật chứ không đếm dòng. (Sách ở trường thường viết là $n(A)$.) Tưởng chỉ người hay bị gọi đi giữ cửa mới đếm nhầm, hóa ra ai cũng có thể vấp. Tập hợp $\{2,\ \tfrac42,\ 1+1,\ 5\}$ có mấy phần tử? Hai. Ba cách viết đầu là ba cái tên của cùng một số.

::: {.verse}
**Hỏi chuyện chiếc hộp**

| Hỏi ai vào hộp đầu tiên,
|     Hộp im: chuyện ấy chẳng phiền nhớ đâu.
| Thìa vào mấy lượt từ đầu?
|     Hộp rằng: "Có đấy", một câu chẳng thừa.
| Ấm trà có đó hay chưa?
|     Đáp rằng: "Không có", xin thưa một lời.
| Hỏi đi hỏi lại, hộp ơi,
|     Chữ "không", chữ "có" muôn đời giữ nguyên.
:::

## Những chiếc hộp không có danh sách

Ngoài hành lang có bốn chiếc hộp chẳng kèm danh sách nào, trên nắp chỉ ghi một chữ cái. Có muốn cũng không ai viết nổi danh sách cho chúng, vì đồ bên trong kể mãi không hết.

| Chữ cái | Trong hộp có gì | Một thứ có trong hộp | Một thứ không có |
|---|---|---|---|
| $\mathbb N$ | Các số tự nhiên $0,1,2,3,\ldots$ | $7$ | $-1$ |
| $\mathbb Z$ | Các số nguyên: những số trên và $-1,-2,-3,\ldots$ | $-1$ | $\tfrac12$ |
| $\mathbb Q$ | Các số hữu tỉ: mọi phân số có tử và mẫu nguyên, mẫu khác $0$ | $\tfrac12$ | $\sqrt2$ |
| $\mathbb R$ | Các số thực: mọi điểm trên trục số, cây thước dài vô tận và không có kẽ hở | $\sqrt2$ | Con vịt |

(Vì sao $\sqrt2$ không phải là phân số, Chương 3 đã chứng minh.)

Ba dấu chấm nghĩa là "cứ thế mà tiếp tục", nhưng mỗi người có thể hiểu chữ "thế" một kiểu. Sau $2,4,\ldots$ người này viết $6$, người kia viết $8$. Với những hộp lớn có cách nói rõ hơn: viết ra câu hỏi dùng để chọn đồ.

## Câu hỏi biết chọn đồ

Bà Quonna muốn biết món nào trong hộp đồ bếp sẽ lăn lung tung trên xe. Alice bèn bày cả năm món lên bàn, còn Oliver nhấc một đầu bàn lên một chút. Cây nến lăn xuống, cuộn dây lăn xuống, ba món còn lại đứng yên. Hai món biết lăn được xếp vào một hộp riêng:

$$\{x\in A\mid x\text{ biết lăn}\}=\{\text{cuộn dây},\ \text{nến}\}$$

Đọc là: "tập hợp các $x$ thuộc $A$ sao cho $x$ biết lăn". Trước vạch đứng là chiếc hộp có sẵn mà ta lấy đồ ra, sau vạch đứng là câu hỏi. Một vật được vào hộp mới khi và chỉ khi nó đã ở trong hộp cũ *và* câu trả lời là có. Chữ $x$ chỉ là ngón tay lần lượt trỏ vào từng món. Thay bằng chữ $y$ thì vẫn được chiếc hộp ấy.

![Hình 4. Câu hỏi chọn đồ từ chiếc hộp có sẵn. Hai món lăn, ba món đứng yên.](figs/04-vi.svg)

"Sao không viết gọn là mọi thứ biết lăn?" Oliver hỏi. Viết thế đỡ được nửa dòng. Bà Quonna lật đến điều 4 và đọc: "Đồ cho hộp mới chỉ được lấy từ một chiếc hộp đã có." Nếu không, bà bảo, bà sẽ phải gói tất cả bánh xe trong vương quốc.

Nghe thì có vẻ khó tính. Nhưng chiếc hộp ban đầu quan trọng thật, cứ thử với các số là thấy. Hãy hỏi mỗi số xem bình phương của số ấy có nhỏ hơn $5$ không:

$$
\begin{gathered}
\{x\in\mathbb N\mid x^2<5\}=\{0,1,2\}\\
\{x\in\mathbb Z\mid x^2<5\}=\{-2,-1,0,1,2\}
\end{gathered}
$$

Câu hỏi giống nhau mà hai hộp khác nhau. (Số $3$ không ở trong hộp nào, vì $9$ không nhỏ hơn $5$.) Nếu hỏi các số thực thì $1{,}5$ cũng được vào, cả $2{,}2$ nữa, và mọi số khác nằm giữa $-\sqrt5$ và $\sqrt5$. Không danh sách nào ghi xuể.

![Hình 5. Một câu hỏi, ba chiếc hộp. Kết quả tùy thuộc vào chiếc hộp mà ta đem câu hỏi đến.](figs/05-vi.svg)

Còn một cách viết thứ hai cũng có vạch đứng, nhưng xếp ngược lại. Trong $\{2k\mid k\in\mathbb Z\}$, chiếc hộp có sẵn nằm *sau* vạch, còn trước vạch là thứ ta làm ra từ mỗi vật trong hộp. Đọc là: *tập hợp các số $2k$ với $k$ là số nguyên*. Từ $-1,0,1,2$ ta được $-2,0,2,4$, và cứ thế được mọi số chẵn.

Có những khúc trên trục số hay dùng đến nỗi phải đặt tên riêng. Dấu ngoặc vuông lấy cả đầu mút, dấu ngoặc tròn bỏ đầu mút ra. Lấy cả hai đầu mút thì gọi là **đoạn**, bỏ cả hai thì gọi là **khoảng**, chỉ lấy một thì gọi là **nửa khoảng**.

| Ký hiệu | Số $x$ thuộc tập hợp này khi và chỉ khi | Có số $1$ không? Có số $3$ không? |
|---|---|---|
| đoạn $[1;3]$ | $1\le x\le3$ | có, có |
| khoảng $(1;3)$ | $1<x<3$ | không, không |
| nửa khoảng $[1;3)$ | $1\le x<3$ | có, không |
| nửa khoảng $[1;+\infty)$ | $1\le x$ | có, có |

Dấu $+\infty$ (dương vô cực) không phải là một số. Nó chỉ báo rằng phía ấy không có điểm cuối, nên bên cạnh nó luôn là dấu ngoặc tròn.

![Hình 6. Chấm đặc là có lấy, chấm rỗng là không lấy.](figs/06-vi.svg)

## Chiếc hộp chẳng đựng gì

Dưới đáy tủ, Oliver tìm được một chiếc hộp dẹt màu xám. Danh sách kèm theo là một tờ giấy trắng. Cậu định đem vứt, nhưng Alice hỏi hộp có thìa không, và hộp đáp. Cô hỏi có vịt gỗ không, hộp cũng đáp. Hỏi gì hộp cũng trả lời, và lần nào cũng là không. Ta chỉ được đòi ở một chiếc hộp có thế. Vậy đây cũng là một tập hợp, gọi là **tập rỗng**, ký hiệu $\varnothing$. Cũng có thể tạo ra tập rỗng bằng một câu hỏi không ai đáp là có: $\{x\in\mathbb N\mid x+1=0\}=\varnothing$.

Sợ hộp xám thất lạc, Oliver đặt nó vào một chiếc hộp lớn, một mình nó thôi, rồi viết lên nắp chữ RỖNG. Đó là lỗi thứ hai của cậu trong ngày. Trong hộp lớn bây giờ có một vật, và vật ấy là một chiếc hộp:

$$|\varnothing|=0,\qquad|\{\varnothing\}|=1$$

Hộp cũng là một vật, nên hộp cũng làm phần tử được. Tập hợp $\{1,\{1,2\}\}$ có hai phần tử: số $1$ và chiếc hộp $\{1,2\}$. Số $2$ không phải là phần tử của tập hợp này. Số $2$ nằm trong hộp nhỏ, phải mở hộp nhỏ ra mới gặp.

![Hình 7. Một hộp rỗng, một hộp đựng hộp rỗng, và một hộp đựng một số với một chiếc hộp.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Năm ý của câu chuyện dựa vào đâu. Tất cả đều đứng trên câu hỏi duy nhất ấy.](figs/08-vi.svg)

::: {.verse}
**Đồ xếp hôm thứ Hai**

| Giấy ghi thìa hai lượt,
| Trong hộp có năm thôi.
| Nghiêng bàn, ai ở lại?
| Nến với dây lăn rồi.
|
| Hộp xám dưới đáy tủ,
| Hỏi gì cũng lắc đầu.
| Đem bỏ vào hộp lớn,
| Hộp lớn có rỗng đâu!
:::

Bà Quonna xóa chữ RỖNG, viết vào đó số $1$. Rồi bà gõ vào chiếc rương cạnh cửa, và chiếc rương kêu lách cách. Nghe như có vật gì nho nhỏ. Danh sách của rương không hề ghi món ấy, vậy mà rõ là nó ở trong đó. Có vật nào vừa ở trong hộp lại vừa không ở trong hộp được không?

## Bí mật toán học

Mũi tên hai đầu $\iff$ đọc là "khi và chỉ khi".

> **Tập hợp và phần tử**
>
> Một **tập hợp** $A$ được xác định bởi các phần tử của nó: với mỗi đối tượng $x$, hoặc $x\in A$, hoặc $x\notin A$. Trong cách viết $\{a,b,c\}$, thứ tự và sự lặp lại không có ý nghĩa gì. Số phần tử của một tập hợp hữu hạn là $|A|$.
>
> Nếu $A$ là một tập hợp và $P(x)$ là một câu nói về $x$ thì với mỗi vật $a$
>
> $$a\in\{x\in A\mid P(x)\}\iff a\in A\text{ và }P(a)$$
>
> **Tập rỗng** $\varnothing$ không có phần tử nào. Tập hợp $\{\varnothing\}$ có một phần tử.

$P(x)$ là một câu có chỗ trống, như ở Chương 2: đặt một vật vào chỗ của $x$ thì câu ấy trở thành đúng hoặc sai. Sách ở trường gọi đó là mệnh đề chứa biến. Trong bếp, $P(x)$ là "$x$ biết lăn", và $P(\text{nến})$ đúng. Dòng có mũi tên dùng được theo cả hai chiều. Biết một vật ở trong hộp mới, ta biết ngay hai điều về nó. Còn muốn chỉ ra rằng một vật ở trong hộp mới, ta phải kiểm tra hai việc: nó đã ở trong hộp cũ, và câu trả lời là có.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $x\in A$ | Hộp đáp: có | Câu hỏi duy nhất về một tập hợp |
| $\{a,b,c\}$ | Bản danh sách không kể thứ tự, không kể lặp lại | Viết các tập hợp nhỏ |
| $\{x\in A\mid P(x)\}$ | Chiếc bàn Oliver nhấc nghiêng | Viết các tập hợp quá lớn, không ghi hết được |
| $[a;b)$ | Một chấm đặc và một chấm rỗng | Các khúc của trục số |
| $\varnothing$ và $\{\varnothing\}$ | Hộp dẹt màu xám, và chiếc hộp lớn đựng nó | Nhớ rằng hộp nằm trong hộp là một vật |

## Thử nghĩ xem

1. Tập hợp $\{3,\ 1+2,\ \tfrac62,\ \{3\}\}$ có mấy phần tử?
2. Hãy liệt kê các phần tử của $\{x\in\mathbb Z\mid x^2<10\}$. Nếu hỏi trong $\mathbb N$ thì có gì khác?
3. Một người xếp vào hộp các số $0,2,4,6,8$. Một người khác xếp vào hộp mọi chữ số tận cùng mà một số tự nhiên chẵn có thể có. Hai người có xếp cùng một tập hợp không?

::: {.answers}
**Lời giải.** 1. Hai. $3$, $1+2$ và $\tfrac62$ là cùng một số. Chiếc hộp $\{3\}$ là một vật khác. 2. $\{-3,-2,-1,0,1,2,3\}$, vì $3^2=9$ nhỏ hơn $10$ còn $4^2=16$ thì không. Trong $\mathbb N$ chỉ còn $0,1,2,3$. 3. Có. Chữ số tận cùng của một số chẵn luôn là một trong năm số ấy, và cả năm số đều xuất hiện, chẳng hạn ở chính số đó. Tập hợp được mô tả bằng cách nào không quan trọng.
:::

## Ghi chú lịch sử

**Một câu của năm 1895.** Georg Cantor mở đầu công trình lớn cuối cùng của mình về tập hợp bằng cách nói tập hợp là gì. Theo bản dịch tiếng Anh năm 1915, lập một tập hợp là gom những "đối tượng xác định và phân biệt" của trực giác hay của tư duy thành một toàn thể. Chữ Cantor dùng là *Menge*, một từ thường ngày trong tiếng Đức, nghĩa là một đống hay một đám đông. Ngay sau đó ông gọi các đối tượng ấy là phần tử, và viết tập hợp bằng dấu ngoặc nhọn. Chữ "xác định" chính là tiếng có hoặc tiếng không của chiếc hộp, còn chữ "phân biệt" là lí do chiếc thìa không thể ở trong đó hai lần.

*Nguồn: Georg Cantor, Contributions to the Founding of the Theory of Transfinite Numbers, P. E. B. Jourdain dịch, 1915, trang đầu của bài thứ nhất.*

**Một chữ cái thay cho chữ "là".** Dấu "thuộc" là của Giuseppe Peano. Ông dùng dấu ấy năm 1889, trong một cuốn sách nhỏ về số học viết bằng tiếng Latinh. Đó là chữ epsilon, chữ cái đầu của một từ Hi Lạp có nghĩa là "là", và Peano nói nó thay cho từ *est* của tiếng Latinh. Dấu có gạch chéo $\notin$ ra đời muộn hơn. Hình như nó được in lần đầu năm 1939, trong một cuốn sách đề tên tác giả là Nicolas Bourbaki.

*Nguồn: Earliest Uses of Symbols of Set Theory and Logic và The beginnings of set theory, MacTutor, Đại học St Andrews.*
