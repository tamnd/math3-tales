---
title: Chiếc hộp trong chiếc hộp
form: 2
quote: "Tôi kêu lách cách thì đã sao? Thử nằm ở một nơi mà danh sách nơi ấy không có tên mình xem."
by: "Chiếc cúc của một cái áo khoác xanh"
---

Từ bữa sáng, chiếc áo khoác của Oliver khép lại được là nhờ một chiếc cúc và nhờ phép lịch sự. Chiếc cúc thứ hai đã nhảy đi đâu mất, chưa thấy về. Cho nên khi trong chiếc rương cạnh cửa có vật gì nho nhỏ kêu lách cách, cậu đoán ngay được là ai.

Bà Quonna lấy danh sách của rương ra xem. Một đồng hồ, một chiếc đèn, một hộp thiếc nhỏ: ba món, không có cúc. Rồi bà làm đúng việc mà điều 1 cho phép. Bà hỏi rương có cúc không, và rương đáp là không.

Oliver áp tai vào nắp, bà Quonna lắc rương. Cách, cách, cách. Có ai trong ấy bảo là có.

Không bên nào nói dối cả. Sao lại thế được?

## Hai cách cất một chiếc cúc

Họ mở nắp rương. Đây là đồng hồ, đây là đèn, và đây là hộp thiếc. Alice mở hộp thiếc ra, trong đó có chiếc cúc và một cây kim. Chắc cây kim cũng đang đi tìm cái áo ấy.

Bây giờ thì rõ rồi. Cúc ở trong hộp thiếc, hộp thiếc ở trong rương. Trong lời nói hằng ngày, chữ "trong" chui qua được mọi cái nắp. Chiếc cúc vì thế ở trong hộp thiếc, trong rương, trong nhà, và trong cả vương quốc nữa. Còn dấu $\in$ ở câu chuyện 4.1 thì không chui qua nắp. Dấu ấy hỏi về đồ của *chính* chiếc hộp này, mà hộp thiếc đậy nắp thì tính là một món. Gọi hộp thiếc là $T$, chiếc rương là $C$, ta có

$$
\begin{gathered}
T=\{\text{cúc},\ \text{kim}\}\qquad C=\{\text{đồng hồ},\ \text{đèn},\ T\}\\
\text{cúc}\in T,\qquad T\in C,\qquad\text{cúc}\notin C
\end{gathered}
$$

![Hình 1. Cúc ở trong hộp thiếc, hộp thiếc ở trong rương. Danh sách của rương chỉ ghi ba món.](figs/01-vi.svg)

Bà Quonna còn một cách xếp nữa, dành cho những khách thích nhìn thấy cúc của mình. Bà dốc đồ trong hộp thiếc ra rương rồi cất hộp thiếc đi. Bây giờ trong rương có bốn món: đồng hồ, đèn, cúc và kim. Alice gọi chiếc rương lúc này là $D$.

![Hình 2. Bên trái, hộp thiếc là một món trong rương. Bên phải, đồ của hộp thiếc nằm trong rương, còn hộp thiếc đã cất đi.](figs/02-vi.svg)

Cả hai lần đều có thể nói: "Đồ trong hộp thiếc đang ở trong rương." Nhưng hỏi cho chính xác thì hai lần trả lời ngược nhau:

| Câu hỏi | $C$, hộp thiếc đậy nắp | $D$, hộp thiếc đã dốc ra |
|---|---|---|
| Cúc có trong rương không? | Không | Có |
| Hộp thiếc có trong rương, như một món, không? | Có | Không |
| Có phải món nào của hộp thiếc cũng là món của rương không? | Không | Có |

Câu cuối là câu hỏi mới. Câu này hỏi một lượt về tất cả các món của một hộp: có tìm thấy đủ cả ở hộp kia không? Nếu đủ, tập hợp thứ nhất là **tập con** của tập hợp thứ hai, hay là một phần của tập hợp ấy, và ta viết $T\subseteq D$. (Sách ở trường thường viết là $T\subset D$.) Khi hộp thiếc đậy nắp thì không được như thế, ta viết $T\not\subseteq C$: cúc thuộc $T$, nhưng cúc không phải là một trong ba món của $C$.

Vậy bên trái dấu $\in$ là một món đồ, còn bên trái dấu $\subseteq$ là một chiếc hộp, và ta tìm từng món của nó ở hộp bên phải. Có khi nào cả hai cùng đúng không? Có, nếu cất một vật hai lần, một lần để rời, một lần trong hộp nhỏ. Tập hợp $\{1,\{1\}\}$ có hai phần tử: số $1$ và hộp nhỏ $\{1\}$. Vậy $\{1\}$ là một phần tử. Nó cũng là một tập con, vì món duy nhất của nó là số $1$, mà số $1$ còn nằm rời ở đó nữa.

![Hình 3. Hộp lớn đựng một số 1 để rời và một hộp nhỏ có số 1 bên trong. Hộp nhỏ là một phần tử. Nhờ số 1 để rời, nó còn là một tập con.](figs/03-vi.svg)

::: {.verse}
**Lời chiếc cúc**

| Tôi nằm trong hộp thiếc con,
|     Hộp trong rương, nắp vẫn còn kín hơi.
| Hỏi rương, rương chẳng nhắc tôi:
|     Đồng hồ, đèn, hộp, thế thôi, hết lời.
| Đổ tôi ra, cất hộp rồi,
|     Hỏi rương, rương bảo: "Trong tôi có mà!"
| Cúc này vẫn cúc hôm qua,
|     Chỉ vì bỏ nắp, hóa ra khác lời.
:::

## Làm sao biết chắc là tập con

Hộp thiếc có hai món thì chỉ cần nhìn. Nhưng trên kệ ngoài hành lang có hộp $S$ đựng mọi bội của $6$, và bên cạnh là hộp $E$ đựng mọi số chẵn. $S$ có phải là tập con của $E$ không?

Oliver lấy ra $6$, $12$, $-18$ và $600$. Số nào cũng chẵn. Cậu sắp viết chữ "có" thì nhìn lại xem trong hộp còn bao nhiêu số, và trông cứ như chưa ai lấy ra số nào.

Bốn số chưa phải là tất cả, biết đâu số lấy ra ngày mai lại lẻ. Alice làm cách khác. Cô nhắm mắt và lấy từ $S$ ra một số $n$ *bất kì*. Cô không biết đó là số nào. Cô chỉ biết một điều, vì số ấy ở hộp này mà ra: nó bằng $6$ nhân với một số nguyên $k$ nào đó. Thế là đủ, vì khi ấy

$$n=6k=2\cdot(3k)$$

mà gấp đôi một số nguyên thì là số chẵn. Cô không dùng đến điều gì riêng của số mình cầm. Ai lấy ra số khác cũng đọc lại được y nguyên những lời ấy. Vậy $S\subseteq E$, và đây là một chứng minh cho cả hộp.

![Hình 4. Các bội của 6 giữa những số chẵn từ -12 đến 24. Hình chỉ vẽ được bảy bội. Lập luận với 6k thì đúng cho tất cả, kể cả các bội nhỏ hơn 0.](figs/04-vi.svg)

Theo chiều ngược lại, một số thôi cũng đủ làm hỏng chuyện. Số $4$ thuộc $E$ nhưng không thuộc $S$, vì $4$ nằm giữa $0$ và $6$, mà ở quãng ấy không có bội nào của $6$. Vậy $E\not\subseteq S$. Tập con không phải là cả hộp thì gọi là **tập con thực sự**: $S\subsetneq E$.

| Điều muốn nói | Muốn chứng tỏ là đúng | Muốn chứng tỏ là sai |
|---|---|---|
| $A\subseteq B$ | Lấy một phần tử bất kì của $A$ rồi nêu lí do nó thuộc $B$ | Đưa ra một phần tử thuộc $A$ mà không thuộc $B$ |
| $A=B$ | Chứng tỏ $A\subseteq B$ và cả $B\subseteq A$ | Đưa ra một phần tử chỉ thuộc một trong hai tập hợp |

Các hộp số của 4.1 cũng nối nhau như thế, hộp trước là tập con của hộp sau. Ở mỗi bước đều có một số mới làm chứng rằng hộp đã lớn thêm:

$$\mathbb N\subsetneq\mathbb Z\subsetneq\mathbb Q\subsetneq\mathbb R$$

![Hình 5. Mỗi hộp là tập con của hộp tiếp theo. Con số nằm ngoài mỗi vòng cho thấy hộp tiếp theo lớn hơn.](figs/05-vi.svg)

Tập con của một tập con vẫn là tập con. Nếu $A\subseteq B$ và $B\subseteq C$ thì $A\subseteq C$: phần tử của $A$ thuộc $B$, đã thuộc $B$ thì thuộc $C$. Với dấu $\in$ thì không bắc cầu được như thế, và chiếc cúc đứng ra làm chứng. Cúc ở trong hộp thiếc, hộp thiếc ở trong rương $C$, vậy mà cúc không phải là một món của $C$.

## Lấy được gì từ một chiếc hộp rỗng?

Bà Quonna đặt chiếc hộp dẹt màu xám trong tủ bếp cạnh rương rồi ghi: "Một phần của rương". Oliver phản đối. Trong hộp chẳng có gì, thì làm sao là một phần của cái gì được.

"Vậy cậu chỉ ra chỗ tôi sai đi," bà Quonna nói. Muốn thế, cậu phải đưa ra một món có trong hộp xám mà không có trong rương. Oliver thò tay vào đến cổ tay. (Hộp chỉ sâu có thế.) Cậu sờ đủ bốn góc, rồi rút ra bàn tay của mình.

Chẳng có gì mà đưa. "Mỗi món trong hộp xám đều có trong rương" là câu nói về không món nào cả. Câu ấy chỉ sai khi có một món của hộp xám bị thiếu trong rương, mà món như thế thì không có. Vậy câu ấy đúng, với chiếc rương này và với mọi hộp khác:

$$\varnothing\subseteq A\qquad\text{với mọi tập hợp }A$$

Còn $\varnothing\in A$ chỉ đúng khi có người đã đặt một chiếc hộp rỗng vào $A$. Trong rương thì không có.

![Hình 6. Muốn bác lời bà Quonna, Oliver phải lấy được một món trong hộp xám. Tay cậu chẳng có gì.](figs/06-vi.svg)

## Một lượt đi, một lượt về

Khi nào hai chiếc hộp là cùng một tập hợp? Khi mỗi món ở hộp này đều có ở hộp kia, *và* ngược lại. Đó là hai việc. Oliver viết một danh sách mới cho chiếc rương $D$: đồng hồ, đèn, cúc. Cậu dò từng dòng, cả ba món đều có trong rương, và cậu bảo thế là khớp. Đó mới là việc thứ nhất. Để nhắc việc thứ hai, bà Quonna giơ cây kim lên và nhìn cậu qua lỗ kim.

Làm với số cũng dễ quên việc thứ hai y như vậy. Lấy tập hợp $L=\{x\in\mathbb R\mid x^2<4\}$ và khoảng $(-3;3)$. Nếu $x^2$ nhỏ hơn $4$ thì cũng nhỏ hơn $9$, nên $x$ nằm giữa $-3$ và $3$. Điều đó đúng, nhưng chỉ cho biết $L\subseteq(-3;3)$. Ở lượt về, số $2{,}5$ bị rớt lại. Nó nằm trong khoảng ấy, mà bình phương của nó là $6{,}25$.

![Hình 7. Tập hợp L là tập con thực sự của khoảng từ -3 đến 3. Số 2,5 cho thấy điều đó.](figs/07-vi.svg)

Khoảng đúng là $(-2;2)$, và lần này cả hai lượt đều trót lọt. Nếu $x$ nằm giữa $-2$ và $2$ thì $x$ cách số $0$ chưa đến $2$, nên bình phương nhỏ hơn $4$. Vậy $(-2;2)\subseteq L$. Chiều kia thì hỏi về một số *không* nằm ở đó sẽ dễ hơn. Số ấy cách số $0$ ít nhất là $2$, nên bình phương ít nhất là $4$, và nó không thuộc $L$. Vậy mọi số của $L$ đều phải nằm giữa $-2$ và $2$, tức là $L=(-2;2)$.

Từ đây còn suy ra một điều nữa. Trên gác xép có thêm một chiếc hộp dẹt, cũng rỗng như chiếc thứ nhất. Vậy có nhiều tập rỗng chăng? Hộp thứ nhất là tập con của hộp thứ hai, vì tập rỗng là tập con của mọi tập hợp. Hộp thứ hai là tập con của hộp thứ nhất, cũng vì lẽ đó. Vậy hai tập hợp ấy bằng nhau, và bà Quonna ghi vào hóa đơn một dòng cho cả hai.

## Con đường đã đi

![Hình 8. Hai câu hỏi về những chiếc hộp, và những gì suy ra từ câu thứ hai.](figs/08-vi.svg)

::: {.verse}
**Muốn cho chắc**

| Nhắm mắt lấy một món,
| Món nào cũng được thôi.
| Lí do đúng cho nó
| Là đúng cả hộp rồi.
|
| Còn muốn nói không phải,
| Tìm một món thôi mà.
| Hộp kia không có nó:
| Đủ rồi, khỏi tìm xa.
|
| Hộp xám chẳng đựng gì,
| Ai lấy được món nào?
| Hộp nào cũng nhận nó
| Làm tập con, lạ sao!
|
| Đi sang rồi quay lại,
| Cả hai lượt đều xong,
| Thì hai hộp là một,
| Khác nắp mà chung lòng.
:::

Có sẵn kim, bà Quonna khâu lại chiếc cúc, và Oliver được buông tay khỏi vạt áo. Ngoài sảnh, hai chiếc vòng bằng dây thừng đã nằm sẵn trên sàn. Một vòng dành cho đồ bạc, vòng kia dành cho đồ pha trà. Sảnh đã gọn gàng, trừ một chiếc ấm trà bằng bạc cứ bị bưng từ vòng này sang vòng kia rồi lại bưng về. Một vật thuộc về cả hai nơi thì đứng ở đâu?

## Bí mật toán học

> **Tập con:** $A\subseteq B$ nghĩa là: với mỗi $x$, nếu $x\in A$ thì $x\in B$. Nếu thêm $A\ne B$ thì $A$ là tập con thực sự, viết là $A\subsetneq B$.
>
> **Luôn đúng:** $\varnothing\subseteq A$ và $A\subseteq A$. Từ $A\subseteq B$ và $B\subseteq C$ suy ra $A\subseteq C$.
>
> **Bằng nhau:** $A=B$ khi và chỉ khi $A\subseteq B$ và $B\subseteq A$. Vì thế chỉ có một tập rỗng.

Dấu $\subseteq$ trông như dấu $\le$ có cái mũi tròn, và nét gạch dưới cũng làm cùng một việc: cho phép hai tập hợp bằng nhau. Ở dấu $\subsetneq$, nét ấy bị gạch bỏ. Một chứng minh cho $A\subseteq B$ mở đầu bằng "Lấy $x$ là một phần tử bất kì của $A$" và kết thúc bằng "vậy $x$ thuộc $B$". Ở giữa là lí do, và trong lí do ấy chỉ được dùng một điều về $x$: $x$ thuộc $A$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\text{cúc}\notin C$ | Hộp thiếc đậy nắp | Dấu $\in$ không chui qua nắp |
| $T\subseteq D$ | Hộp thiếc dốc ra rương | Hộp này là tập con của hộp kia |
| Lấy $x$ bất kì của $A$ | Alice nhắm mắt | Chứng minh $A\subseteq B$ |
| $\varnothing\subseteq A$ | Bàn tay không của Oliver | Tập rỗng là tập con của mọi tập hợp |
| $A=B$ | Một lượt đi, một lượt về | Hai chứng minh, mỗi chiều một cái |

## Thử nghĩ xem

1. Cho $B=\{1,\{2\}\}$. Trong bốn câu $\varnothing\subseteq B$, $\varnothing\in B$, $\{2\}\in B$, $\{2\}\subseteq B$, những câu nào đúng?
2. Hãy chứng tỏ mỗi bội của $4$ đều chẵn, và tập hợp các bội của $4$ là tập con thực sự của tập hợp các số chẵn.
3. Có người muốn chứng minh $A=B$. Người ấy chỉ ra rằng vật nào không thuộc $A$ thì cũng không thuộc $B$. Như vậy đã xong chưa?

::: {.answers}
**Lời giải.** 1. Câu thứ nhất và câu thứ ba. $\varnothing$ là tập con của mọi tập hợp, nhưng chưa ai đặt nó vào $B$. Hộp $\{2\}$ là một phần tử của $B$. Hộp ấy không phải là tập con của $B$, vì số $2$ không nằm rời trong $B$. 2. Lấy một bội bất kì của $4$. Nó là $4k=2\cdot(2k)$, nên là số chẵn. Số $2$ chẵn nhưng không phải là bội của $4$. 3. Chưa. Người ấy mới chỉ ra rằng vật nào thuộc $B$ thì phải thuộc $A$, tức là $B\subseteq A$. Còn thiếu chiều từ $A$ sang $B$.
:::

## Ghi chú lịch sử

**Một chữ cái từ Na Uy.** Ký hiệu $\varnothing$ được in lần đầu năm 1939, trong cuốn sách của một nhóm nhà toán học Pháp cùng kí tên chung là Nicolas Bourbaki. André Weil, một người trong nhóm, kể trong hồi kí rằng ông chịu trách nhiệm về ký hiệu này. Ông viết rằng nó lấy "từ bảng chữ cái Na Uy", và trong nhóm chỉ có ông biết bảng chữ cái ấy. Nhiều năm sau, con gái ông là Nicolette học ký hiệu này ở trường, và ông kể với con rằng chính mình đã đưa nó vào.

*Nguồn: Earliest Uses of Symbols of Set Theory and Logic, MacTutor, Đại học St Andrews, có trích A. Weil, The Apprenticeship of a Mathematician, 1992.*
