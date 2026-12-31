---
title: Hai chiếc vòng trên sàn
form: 2
quote: "Sáng nay tôi qua lại sảnh nhà này mười một lượt, thế mà vẫn chưa ai rót lấy một chén."
by: "Chiếc ấm trà bằng bạc"
---

Oliver lo đồ bạc, Alice lo đồ pha trà. Chia việc thế là công bằng, và mọi chuyện êm đẹp cho đến lúc gặp chiếc ấm trà.

Đó là một chiếc ấm trà bằng bạc. Oliver đặt nó vào vòng bên trái, nơi chân nến và chiếc chuông đã đứng sẵn. Alice đi ngang, thấy bộ đồ trà thiếu ấm, liền đặt nó sang vòng bên phải, cạnh cái tách. Oliver quay lại và thấy mất ấm. Đến lượt thứ mười một thì nắp ấm kêu lập cập, còn hai bạn bắt đầu nói "làm ơn" bằng một giọng chẳng thân thiện chút nào.

Trong sảnh có mười món đồ. Trên sàn có hai chiếc vòng bằng dây thừng, vòng trái cho mọi thứ làm bằng bạc, vòng phải cho mọi thứ dùng để pha trà. Một chiếc ấm không thể đứng ở hai nơi. Hay là có thể?

## Chỗ hai vòng gối lên nhau

Bà Quonna không đụng đến chiếc ấm. Bà lấy mũi giày hất sợi dây bên trái, kéo nó gối lên vòng bên phải một chút. Thế là có một mảnh sàn nằm trong cả hai vòng. Bà đặt ấm trà vào đó, và ấm vừa đứng trong vòng trái vừa đứng trong vòng phải mà không phải nhúc nhích. Cái kẹp gắp đường mới bị bưng qua bưng lại có bốn lần, cũng được cho vào đứng cùng.

![Hình 1. Lúc trước: ấm trà đi đi về về. Lúc sau: hai vòng gối lên nhau, ấm trà đứng trong cả hai.](figs/01-vi.svg)

Gọi $A$ là tập hợp các đồ bạc, $B$ là tập hợp các đồ pha trà. Mảnh sàn ở giữa là **giao** của $A$ và $B$, viết là $A\cap B$. Trong đó có những món thuộc $A$ *và* thuộc $B$. Toàn bộ phần sàn nằm trong các vòng dây là **hợp** của $A$ và $B$, viết là $A\cup B$. Trong đó có những món thuộc $A$ *hoặc* thuộc $B$.

$$
\begin{gathered}
A=\{\text{ấm trà},\ \text{kẹp gắp đường},\ \text{chân nến},\ \text{chuông}\}\\
B=\{\text{ấm trà},\ \text{kẹp gắp đường},\ \text{tách},\ \text{cái ủ ấm},\ \text{cái lọc trà}\}\\
A\cap B=\{\text{ấm trà},\ \text{kẹp gắp đường}\}\\
|A|=4,\qquad|B|=5,\qquad|A\cap B|=2
\end{gathered}
$$

(Cái ủ ấm là chiếc áo bông giữ cho ấm trà khỏi nguội.) Phải cẩn thận với chữ "hoặc". Ở bàn trà, khi được mời "sữa hoặc chanh", ta hiểu là chọn một trong hai. Ai cho cả hai thì được một tách sữa vón cục. Trong toán học, "hoặc" nghĩa là ít nhất một, có cả hai cũng được. Nếu không thế thì ấm trà sẽ phải rời khỏi hợp, chỉ vì nó có tới hai lí do để ở lại.

![Hình 2. Cả mười món trong sảnh. Bảy món đứng trong vòng dây, ba món đứng ngoài. Khung U là cả cái sảnh.](figs/02-vi.svg)

## Thừa hai tờ giấy gói

Mỗi món trong vòng dây cần một tờ giấy gói. Oliver đếm được $4$ món bằng bạc và $5$ món pha trà, bèn đi lấy $4+5=9$ tờ. Gói xong tất cả thì còn thừa hai tờ. Cậu đếm lại, vẫn không sai chỗ nào.

Chỗ sai nằm ở giữa. Ấm trà và kẹp gắp đường đã có trong bốn món kia, lại có cả trong năm món này, nên cậu đếm chúng hai lần. Phải bớt đi một lần:

$$|A\cup B|=|A|+|B|-|A\cap B|=4+5-2=7$$

Trong vòng dây có bảy món. Với người cũng vậy. Ai lấy số hội viên của hai câu lạc bộ cộng lại với nhau là đã đếm hai lần những người có mặt ở cả hai, rồi sẽ thuê thừa ghế.

::: {.verse}
**Ấm trà than thở**

| Bảo tôi bằng bạc, đứng đây,
|     Bảo tôi đựng nước, lại bày vòng bên.
| Nắp rung, quai mỏi, chẳng yên,
|     Trà chưa ai rót, đảo điên đi về.
| Vòng này gối mép vòng kề,
|     Giữa hai vòng có chỗ về cho tôi.
| Kẹp đường cũng ghé vào ngồi,
|     Hai ta chung chỗ, hết trôi dạt rồi.
:::

## Mang cho tôi đồ bạc và đồ trà

Từ cầu thang, bà Quonna gọi xuống: "Mang cho tôi đồ bạc và đồ trà!" Oliver nghe chữ "và", nghĩ ngay đến giao, rồi mang lên hai món: ấm trà và kẹp gắp đường. Bà đang chờ bảy món.

Cậu thuộc kí hiệu rất kĩ mà vẫn mắc, vì trong lời nói hằng ngày chữ "và" làm hai việc. Nó có thể nối hai *đống đồ*, khi ấy phải mang tất cả. Nó cũng có thể nối hai *câu hỏi về cùng một món*, khi ấy chỉ những món đáp "có" cả hai lần mới được mang. Vì thế trước khi chạy đi, nên đổi lời dặn thành câu hỏi dành cho một món.

| Bà Quonna gọi | Câu hỏi cho mỗi món | Kí hiệu | Món được mang lên |
|---|---|---|---|
| "Đồ bạc và đồ trà!" | Bằng bạc, hoặc để pha trà? | $A\cup B$ | 7 món |
| "Đồ bạc nào dùng để pha trà!" | Bằng bạc, và để pha trà? | $A\cap B$ | ấm trà, kẹp gắp đường |
| "Đồ bạc nào không dùng để pha trà!" | Bằng bạc, và không để pha trà? | $A\setminus B$ | chân nến, chuông |
| "Đồ trà nào không bằng bạc!" | Để pha trà, và không bằng bạc? | $B\setminus A$ | tách, cái ủ ấm, cái lọc trà |

Hai hàng cuối có một dấu mới. $A\setminus B$ là **hiệu** của $A$ và $B$: lấy $A$ rồi bỏ ra những gì cũng có trong $B$. Thứ tự ở đây quan trọng. $A\setminus B$ có hai món, $B\setminus A$ có ba món, và không món nào thuộc cả hai. Hai tập hợp $C$ và $D$ không có phần tử chung gọi là **rời nhau**: $C\cap D=\varnothing$. Ba mảnh sàn trong vòng dây đôi một rời nhau, nên cứ yên tâm mà cộng: $2+2+3=7$.

![Hình 3. Vẫn hai vòng ấy, vẽ bốn lần. Phần tô màu lần lượt là hợp, giao và hai hiệu.](figs/03-vi.svg)

Với các khúc của trục số ta cũng làm như vậy, riêng các đầu mút thì hỏi từng điểm một. Lấy $I=[0;3]$ và $J=(2;5)$:

$$
\begin{gathered}
I\cup J=[0;5)\qquad I\cap J=(2;3]\\
I\setminus J=[0;2]\qquad J\setminus I=(3;5)
\end{gathered}
$$

Vì sao $3$ thuộc giao mà $2$ thì không? $3$ là số cuối cùng của $I$ và nằm ở bên trong $J$, nên $3$ đáp "có" hai lần. $2$ thuộc $I$, nhưng $J$ không lấy đầu mút $2$ của mình. Cũng vì thế mà $I\setminus J$ được giữ lại số $2$.

![Hình 4. Hai khúc của trục số và kết quả của bốn dấu.](figs/04-vi.svg)

## Mọi thứ không phải bằng bạc

Lời dặn tiếp theo là: "Cái gì không bằng bạc thì cho lên xe màu xanh lá." Oliver mang ra cái tách, cái ủ ấm, cái lọc trà, chiếc ủng, cái ô và quả địa cầu. Rồi cậu nhìn qua cửa sổ. Cây táo không bằng bạc. Cổng vườn không bằng bạc. Con mèo Euclid ngồi dưới gốc cây cũng không bằng bạc nốt, và Oliver đi tìm một chiếc hộp to.

Alice giữ chặt cửa. "Không bằng bạc" cho biết phải bỏ cái gì, nhưng không cho biết đang tìm ở đâu. Bà Quonna chỉ nói đến cái sảnh này. Tập hợp gồm mọi thứ đang được bàn đến gọi là **tập vũ trụ** $U$. Ở đây $U$ là tập hợp mười món trong sảnh. Có $U$ rồi thì "mọi thứ không thuộc $A$" mới là một tập hợp. Đó là **phần bù** của $A$, viết là $A^c$ (sách ở trường còn viết là $C_UA$):

$$A^c=U\setminus A$$

Phần bù này có $10-4=6$ món, đúng sáu món Oliver đã mang ra lúc đầu. Ở một cái sảnh khác, nó sẽ là một tập hợp khác. Phần bù của $\mathbb N$ trong $\mathbb Z$ chỉ có $-1,-2,-3$ và cứ thế tiếp tục. Trong $\mathbb R$ thì còn có cả $\tfrac12$ và $\sqrt2$.

Có hai quy tắc nhỏ, bây giờ nhìn vào sảnh là thấy. $A^c$ có sáu món. Những món nào trong sảnh *không* nằm trong sáu món ấy? Bốn món bằng bạc. Vậy phần bù của phần bù lại là tập hợp ban đầu: $(A^c)^c=A$. Còn "bằng bạc và không để pha trà" cũng là "thuộc $A$ và thuộc phần bù của $B$": $A\setminus B=A\cap B^c$. (Muốn có $B^c$ thì $B$ cũng phải nằm trong $U$.)

![Hình 5. Phần bù của đồ bạc là những gì còn lại trong sảnh. Khu vườn không tính vào đó.](figs/05-vi.svg)

## Chiếc vòng thứ ba

Để tiện chất đồ lên xe, bà Quonna đặt thêm vòng thứ ba cho mọi thứ có tay cầm. Bây giờ trên sàn có bao nhiêu chỗ đứng khác nhau? Alice lấy ngón tay chỉ và đếm được bảy. Oliver không đếm gì cả. Cậu bảo mỗi món phải trả lời ba câu: có bằng bạc không, có để pha trà không, có tay cầm không? Câu đầu có hai cách trả lời. Với mỗi cách ấy, câu thứ hai lại có hai cách, rồi câu thứ ba cũng hai cách. Vậy có $2\cdot2\cdot2=8$ chỗ, và cậu nói đúng. Alice đã bỏ sót phần sàn ngoài các vòng dây, nơi chiếc ủng và quả địa cầu đứng đáp "không" cả ba lần.

| Bằng bạc? | Để pha trà? | Có tay cầm? | Ai đứng ở đó |
|---|---|---|---|
| có | có | có | ấm trà |
| có | có | không | kẹp gắp đường |
| có | không | có | chuông |
| có | không | không | chân nến |
| không | có | có | tách, cái lọc trà |
| không | có | không | cái ủ ấm |
| không | không | có | ô |
| không | không | không | ủng, quả địa cầu |

![Hình 6. Ba vòng và tám chỗ. Trong sảnh này không chỗ nào bỏ trống.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Một câu hỏi về một món đồ, và mỗi chữ nhỏ biến câu hỏi ấy thành gì.](figs/07-vi.svg)

::: {.verse}
**Lời của những chiếc vòng**

| Hợp thì mời rộng lắm,
| Một vòng nhận là vào.
| Giao chỉ mời món được
| Cả hai vòng cùng chào.
|
| Hiệu lấy vòng thứ nhất
| Rồi bỏ phần chung ra.
| Đổi chỗ hai vòng ấy,
| Đồ còn lại khác xa.
|
| "Không" cần bốn bức vách,
| Phải nói sảnh nào đây.
| Kẻo phải gói cả phố,
| Cả con mèo, cái cây.
:::

Ấm trà là món vào hộp sau cùng, và lần đầu tiên từ bữa sáng nó chịu im. Trong phòng ăn còn mười hai cái tách đang chờ. Một quán cà phê bên kia sông muốn lấy một số tách, và họ gửi sang mảnh giấy chỉ có một dòng: "Xin lấy tách không (vỡ hoặc xanh)." Phải gửi những cái nào?

## Bí mật toán học

> Với hai tập hợp $A$, $B$ và với mỗi $x$:
>
> **Hợp:** $x\in A\cup B$ khi và chỉ khi $x\in A$ hoặc $x\in B$ (hoặc cả hai).
>
> **Giao:** $x\in A\cap B$ khi và chỉ khi $x\in A$ và $x\in B$. Nếu $A\cap B=\varnothing$ thì hai tập hợp rời nhau.
>
> **Hiệu:** $x\in A\setminus B$ khi và chỉ khi $x\in A$ và $x\notin B$.
>
> **Phần bù** trong tập vũ trụ $U$, với $A\subseteq U$: $A^c=U\setminus A$. Khi đó $(A^c)^c=A$, và $A\setminus B=A\cap B^c$ nếu cả $B\subseteq U$.

Dấu $\cup$ hở miệng như một cái nồi, thứ gì cũng ném vào được. Dấu $\cap$ là cái nồi ấy úp xuống, bên dưới chẳng còn mấy chỗ. Trong loại hình vẽ này, hình chữ nhật là $U$, mỗi vòng là một tập hợp. Người ta gọi đó là **biểu đồ Venn**. Quy tắc đếm $|A\cup B|=|A|+|B|-|A\cap B|$ dùng cho các tập hợp hữu hạn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $A\cup B$ | Mọi thứ nằm trong vòng dây | Chữ "hoặc", có cả hai cũng được |
| $A\cap B$ | Ấm trà ở chỗ hai vòng gối lên nhau | Chữ "và", khi hỏi về cùng một món |
| $A\setminus B$ | Chân nến và chiếc chuông | Chữ "và không"; thứ tự quan trọng |
| $A^c$ | Cái sảnh trừ đồ bạc, không kể khu vườn | Chữ "không", sau khi đã nói rõ $U$ |
| $\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$ | Hai tờ giấy gói bị thừa | Đếm mà không đếm trùng |

## Thử nghĩ xem

1. Cho $U=\{1,2,\ldots,10\}$, $A=\{1,2,3,4,5\}$ và $B=\{2,4,6,8,10\}$. Hãy tìm $A\cup B$, $A\cap B$, $A\setminus B$ và $A^c$.
2. Ở một trường có $12$ bạn chơi cờ, $9$ bạn hát trong đội ca, trong đó $5$ bạn tham gia cả hai. Có bao nhiêu bạn tham gia ít nhất một thứ?
3. Khi nào $A\setminus B=A$? Khi nào $A\setminus B=\varnothing$?

::: {.answers}
**Lời giải.** 1. $A\cup B=\{1,2,3,4,5,6,8,10\}$, $A\cap B=\{2,4\}$, $A\setminus B=\{1,3,5\}$, $A^c=\{6,7,8,9,10\}$. 2. $12+9-5=16$. 3. Đẳng thức thứ nhất đúng khi không phải bỏ ra món nào, tức là khi và chỉ khi $A$ và $B$ rời nhau. Đẳng thức thứ hai đúng khi phải bỏ ra tất cả, tức là khi và chỉ khi mọi phần tử của $A$ đều thuộc $B$, hay $A\subseteq B$.
:::

## Ghi chú lịch sử

**Vòng này với vòng kia.** John Venn dạy logic ở Cambridge. Tháng 7 năm 1880, ông giới thiệu các biểu đồ của mình trên tạp chí *Philosophical Magazine*. Trước ông, sách logic đã có những đường tròn, và cách vẽ quen thuộc nhất mang tên Leonhard Euler. Venn cho rằng cách ấy không dùng được cho một môn logic "thật sự tổng quát". Theo cách vẽ của ông, ba vòng chia toàn bộ thành tám miền, và từ tám miền ấy có thể ghép ra $256$ tập hợp khác nhau: mỗi miền hoặc lấy hoặc bỏ, và tám thừa số $2$ nhân với nhau được $256$.

*Nguồn: Earliest Known Uses of Some of the Words of Mathematics (V) và tiểu sử John Venn, MacTutor, Đại học St Andrews.*

**Cỗ máy ném bóng cricket.** Venn còn thích chế tạo máy. Một cỗ máy của ông biết ném bóng cricket. Khi đội tuyển Úc đến thăm Cambridge năm 1909, cỗ máy ấy đã ném loại một trong những ngôi sao của đội đến bốn lần.

*Nguồn: tiểu sử John Venn, MacTutor, Đại học St Andrews.*
