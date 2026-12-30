---
title: Hai cách nhìn cùng một bí mật
form: 2
quote: "Trên mình tôi, chỗ nào cũng là đáp án đúng. Khổ nỗi người ta chỉ cần một chỗ."
by: "Đường phấn của lần cân thứ nhất"
---

Ông Edmund cân thứ gì cũng hai lần. Trà cân hai lần, quế cân hai lần. Có hôm trong tiệm chẳng còn gì, ông đem con mèo ra cân, cũng hai lần, rồi buồn mất cả tuần vì lần sau con mèo nặng hơn lần trước. Tiệm của ông nằm ở góc quảng trường, dưới tấm biển gỗ đề *Edmund và các con. Gia vị, trà và hàng phương xa.* Chưa ai nhìn thấy các con ông bao giờ.

Sáng hôm ấy, ông ngồi bệt giữa đống bao hàng, hai chòm ria rủ xuống như hai đĩa cân bỏ không. Ông đánh mất cuốn sổ ghi khối lượng mọi thứ trong tiệm. Muốn cân lại cũng không được, vì các quả cân đang nằm ở lò rèn chờ sửa, mà cân không có quả cân thì chỉ biết nhún vai. Trưa nay tàu đến lấy hàng, và thuyền trưởng cần biết một bao trà nặng bao nhiêu, một bao quế nặng bao nhiêu.

Ông chỉ còn một mảnh giấy từ tối hôm trước, trên đó ghi hai lần cân. Ông đưa nó cho giáo sư Abel. Giáo sư chưa bao giờ giữ một câu đố cho riêng mình, nên đưa ngay cho cô bé Alice và cậu bạn Oliver.

|| Lần cân | Trên cân có | Khối lượng ||
|---|---|---:|
| Thứ nhất | 1 bao trà và 1 bao quế | 10 kg |
| Thứ hai | 2 bao trà và 1 bao quế | 16 kg |

Bao trà nào cũng nặng như nhau, bao quế nào cũng nặng như nhau. Vậy mỗi loại một bao nặng bao nhiêu?

![Hình 1. Hai lần cân. T là bao trà, Q là bao quế.](figs/01-vi.svg)

## Đoán thì phải khớp cả hai lần cân

Oliver đọc lần cân đầu rồi dừng lại, vì tưởng thế là xong. Hai bao, mười ki-lô-gam. Từ bé cậu đã được dạy là chia phần thì phải công bằng, nên cậu chia cho mỗi bao năm ki-lô-gam. Khớp quá. Alice bèn bắt cậu đọc nốt lần cân thứ hai: hai bao trà và một bao quế sẽ nặng $5+5+5=15$ ki-lô-gam, mà trên giấy ghi $16$.

Muốn nói về một con số chưa biết, ta đặt cho nó một chữ cái. Gọi $x$ là số ki-lô-gam của một bao trà, $y$ là số ki-lô-gam của một bao quế. Những chữ như thế gọi là **ẩn**. Mỗi lần cân bây giờ trở thành một phương trình:

$$\begin{aligned}x+y&=10\\2x+y&=16\end{aligned}$$

Nhiều phương trình phải đúng cùng một lúc thì gọi là một **hệ phương trình**. **Nghiệm** của hệ là cặp số làm cho mọi phương trình đều đúng. Alice thử năm cặp.

| Trà $x$ | Quế $y$ | Lần thứ nhất, phải ra 10 | Lần thứ hai, phải ra 16 | Là nghiệm? |
|---:|---:|---:|---:|---|
| 5 | 5 | 10 | 15 | không |
| 7 | 3 | 10 | 17 | không |
| 7 | 2 | 9 | 16 | không |
| 8 | 0 | 8 | 16 | không |
| 6 | 4 | 10 | 16 | đúng |

Hãy nhìn cột của lần cân thứ nhất. Đã có ba cặp khớp, và còn nhiều cặp khác nữa. Chỉ một phương trình thì chưa đủ để chọn ra một cặp.

Có thể bạn đã nhìn ra đáp số: lần thứ hai chỉ hơn lần thứ nhất đúng một bao trà, và nặng hơn $6$ ki-lô-gam. Mẹo ấy hay, truyện sau sẽ biến nó thành một phương pháp. Nhưng $(6;4)$ là nghiệm duy nhất, hay chỉ là nghiệm đầu tiên ta gặp? Thử từng cặp thì không trả lời được câu này. Giáo sư cầm một viên phấn, dẫn mọi người ra sân.

## Bức tranh theo hàng

Sân sau của tiệm lát đá vuông. Giáo sư kẻ hai vạch phấn làm hai trục. Bước sang phải một bước là bao trà nặng thêm một ki-lô-gam, bước lên một bước là bao quế nặng thêm một ki-lô-gam. Thế là mỗi chỗ trên sân là một cách đoán. Sang phải năm bước, lên năm bước, là chỗ của cặp số Oliver vừa đoán.

Rồi giáo sư giao luật. Oliver chỉ được đứng ở những chỗ mà lần cân thứ nhất đúng, tức là $x+y=10$. Alice chỉ được đứng ở những chỗ mà lần cân thứ hai đúng, tức là $2x+y=16$.

Oliver nhận ra ngay mình phải đi thế nào. Mỗi lần sang phải một bước, trà nặng thêm $1$ ki-lô-gam, nên quế phải nhẹ đi $1$ ki-lô-gam, và cậu phải lùi xuống một bước. Đứng ở đâu cũng vậy, thành ra mọi chỗ của cậu nằm trên một đường thẳng. Cậu cũng có thể đứng lưng chừng giữa hai viên đá, chẳng hạn ở $6{,}5$ và $3{,}5$.

![Hình 2. Mọi chỗ mà lần cân thứ nhất đúng. Cứ sang phải một bước thì phải xuống một bước.](figs/02-vi.svg)

Lần cân của Alice có hai bao trà. Cô sang phải một bước thì cả hai bao cùng nặng thêm, nên cô phải xuống hai bước. Các chỗ của cô cũng nằm trên một đường thẳng, nhưng dốc hơn.

Hai bạn đi lại gần nhau, mắt ai cũng dán vào vạch phấn của mình, như mọi người cẩn thận vẫn làm. Có tiếng "cốp". Ông Edmund ở trong tiệm nghe thấy, và theo thói quen, ông chỉ tiếc là không được nghe thêm một lần nữa cho chắc.

![Hình 3. Bức tranh theo hàng. Chỗ duy nhất cả hai cùng được đứng là nơi hai đường cắt nhau, 6 cho trà và 4 cho quế.](figs/03-vi.svg)

::: {.verse}
**Chạm trán ngoài sân**

| Cậu đi theo đường cậu,
| Tổng mười, chẳng hề sai.
| Cô đi theo đường cô,
| Mười sáu, chẳng nhìn ai.
|
| Cậu qua một, xuống một,
| Cô qua một, xuống hai.
| Người nào cũng cắm cúi,
| Mắt chẳng rời gót hài.
|
| Cốp! Hai vầng trán đụng.
| "Chỗ của tớ đây mà!"
| "Đây cũng là chỗ tớ!"
| Sáu và bốn hiện ra.
:::

Đây là **bức tranh theo hàng**. Mỗi phương trình là một hàng của hệ, và mỗi hàng vẽ ra một đường thẳng. Nghiệm là điểm nằm trên cả hai đường. Điều mà cách thử từng cặp không nói được, giờ ta đã biết: hai đường thẳng khác hướng thì cắt nhau tại đúng một điểm. Vậy hệ có đúng một nghiệm, bao trà nặng $6$ ki-lô-gam, bao quế nặng $4$ ki-lô-gam.

## Bức tranh theo cột

Giáo sư xóa sạch sân rồi hỏi một câu khác: thêm một ki-lô-gam trà thì chuyện gì xảy ra?

Giả sử bao trà nào cũng nặng thêm $1$ ki-lô-gam. Lần cân thứ nhất có một bao trà, nên kết quả tăng $1$. Lần cân thứ hai có hai bao trà, nên kết quả tăng $2$. Ta vẽ điều ấy thành một mũi tên, tức là một vector như ở chương 1, sang phải $1$ và lên $2$. Còn nếu bao quế nào cũng nặng thêm $1$ ki-lô-gam thì cả hai lần cân đều tăng $1$, và đó là mũi tên sang phải $1$, lên $1$.

Vẫn cái sân ấy, nhưng các bước chân đã đổi nghĩa, ta đừng lẫn với lúc nãy. Sang phải một bước là lần cân thứ nhất tăng một ki-lô-gam. Lên một bước là lần cân thứ hai tăng một ki-lô-gam. Chỗ cần đến nằm ở bên phải $10$ bước và phía trên $16$ bước. Phải đi mấy mũi tên trà, mấy mũi tên quế thì tới? Trong các dấu ngoặc dưới đây, số trên cho biết mũi tên sang phải bao nhiêu, số dưới cho biết nó lên bao nhiêu.

$$x\begin{pmatrix}1\\2\end{pmatrix}+y\begin{pmatrix}1\\1\end{pmatrix}=\begin{pmatrix}10\\16\end{pmatrix}$$

![Hình 4. Một ki-lô-gam trà, một ki-lô-gam quế, và cái đích.](figs/04-vi.svg)

Alice đi thử. Sáu mũi tên trà đưa cô đến $(6;12)$, rồi bốn mũi tên quế đưa cô từ đó đến $(10;16)$. Nếu đi một số mũi tên khác, cô đã dừng ở một chỗ khác. Đi một phần của mũi tên cũng được: bao trà nặng $6{,}5$ ki-lô-gam thì ứng với sáu mũi tên rưỡi.

![Hình 5. Bức tranh theo cột. Sáu mũi tên trà và bốn mũi tên quế dừng đúng tại đích.](figs/05-vi.svg)

Đây là **bức tranh theo cột**. Vẽ được như vậy là vì ki-lô-gam nào cũng góp như nhau: ki-lô-gam trà thứ sáu cũng thêm đúng mũi tên mà ki-lô-gam thứ nhất đã thêm. Nhân mỗi mũi tên với một số rồi cộng lại, như $6$ lần $(1;2)$ cộng $4$ lần $(1;1)$, ta được một **tổ hợp tuyến tính** của các mũi tên.

| | Bức tranh theo hàng | Bức tranh theo cột |
|---|---|---|
| Ta vẽ | Mỗi lần cân một đường thẳng | Mỗi loại bao một mũi tên |
| Sang phải một bước là | Bao trà nặng thêm 1 kg | Lần cân thứ nhất tăng 1 kg |
| Lên một bước là | Bao quế nặng thêm 1 kg | Lần cân thứ hai tăng 1 kg |
| Nghiệm là | Điểm mà hai đường cắt nhau | Số lần dùng mỗi mũi tên |

## Một bảng số cho cả hai bức tranh

Bỏ hết chữ trên mảnh giấy, chỉ giữ lại số bao, ta còn một bảng số nhỏ. Bảng số như thế gọi là **ma trận**. Mỗi hàng là một lần cân, mỗi cột là một loại bao.

Cả hệ được viết gọn là $A\mathbf x=\mathbf b$. Trong đó $A$ là bảng ghi số bao, $\mathbf x$ là cặp ẩn, $\mathbf b$ là cặp kết quả trên cân. Muốn nhân $A$ với $\mathbf x$, ta đi dọc từng hàng, lấy số bao mỗi loại nhân với khối lượng một bao loại ấy rồi cộng lại. Với $6$ và $4$, hàng thứ nhất cho $1\cdot6+1\cdot4=10$, hàng thứ hai cho $2\cdot6+1\cdot4=16$.

![Hình 6. Dòng Ax = b viết đầy đủ. Đọc ngang một hàng của A được một phương trình, đọc dọc một cột được một mũi tên.](figs/06-vi.svg)

Đọc $A$ theo hàng thì được hai phương trình. Đọc theo cột thì được đường đi bằng mũi tên, vì $6$ lần cột thứ nhất cộng với $4$ lần cột thứ hai cũng ra đúng hai kết quả ấy.

## Khi hai đường không cắt nhau

Ông Edmund thích quá, bèn đặt luôn một quy tắc: hai loại bao, hai lần cân, một đáp số. Giáo sư lắc đầu và sửa lần cân thứ hai thành $2$ bao trà, $2$ bao quế.

Bây giờ cứ sang phải một bước thì Alice cũng xuống một bước, hệt như Oliver. Nếu cân chỉ $20$ ki-lô-gam thì hai đường trùng nhau, và chỗ nào trên đó cũng là nghiệm. Nếu cân chỉ $21$ ki-lô-gam thì hai đường chạy song song, chẳng bao giờ gặp nhau, và hệ không có nghiệm nào. Khi ấy ít nhất một lần cân đã sai.

Bức tranh theo cột cũng cho thấy chuyện rắc rối này, theo cách riêng. Mũi tên trà là $(1;2)$, mũi tên quế cũng là $(1;2)$. Ai chỉ có hai mũi tên cùng hướng ấy thì cả đời chỉ đi được trên một con đường. Đích $(10;20)$ nằm trên đường, và có rất nhiều cách đi tới. Đích $(10;21)$ nằm ngoài đường, nên đi cách nào cũng không tới.

![Hình 7. Một nghiệm, vô nghiệm, hoặc vô số nghiệm. Hàng trên là bức tranh theo hàng, hàng dưới là bức tranh theo cột.](figs/07-vi.svg)

Vậy đếm số lần cân thì chưa đủ. Điều quyết định là lần cân thứ hai có cho biết thêm điều gì mới không, và có trái với lần thứ nhất không. Truyện 2.4 sẽ xem kỹ chuyện này.

## Nhiều loại bao hơn, và chữ "tuyến tính"

Có ba loại bao thì có ba ẩn, và mỗi lần đoán là một điểm trong không gian. Khi ấy một phương trình không vẽ ra đường thẳng nữa mà vẽ ra một **mặt phẳng**, trải mãi không có bờ. Hãy nhìn vào góc phòng. Hai bức tường gặp nhau ở một cạnh, và sàn nhà cắt cạnh ấy tại một điểm. Ba mặt phẳng ở vị trí thông thường cũng gặp nhau tại một điểm như thế.

![Hình 8. Ba mặt phẳng và điểm chung của chúng, giống như ở góc phòng.](figs/08-vi.svg)

Có một trăm ẩn thì không ai vẽ nổi nữa, nhưng lời nói vẫn như cũ: nghiệm phải khớp với mọi hàng, và nghiệm cho biết phải lấy mỗi cột bao nhiêu lần. Máy chụp cắt lớp ở bệnh viện có nhiều ẩn hơn thế rất xa. Máy chiếu những tia mảnh xuyên qua cơ thể, và sau một phép tính, mỗi tia cho một con số tổng của mọi ô nhỏ nằm trên đường đi. Mỗi tia là một lần cân, mỗi ô nhỏ là một bao hàng.

Muốn làm được vậy, các phương trình phải cùng một kiểu. Trong phương trình **tuyến tính**, còn gọi là phương trình bậc nhất, mỗi ẩn chỉ được nhân với một số cố định, rồi các kết quả được cộng lại. Vì thế $3x-2y=5$ là tuyến tính. Còn $xy=24$ và $x^2+y=10$ thì không. Đồ thị của chúng là đường cong, mà đường cong có thể cắt một đường thẳng tại hai điểm: $xy=24$ cắt đường của Oliver ở $(4;6)$, rồi lại cắt lần nữa ở $(6;4)$.

## Con đường đã đi

![Hình 9. Từ mảnh giấy đến đáp số, theo hai lối.](figs/09-vi.svg)

Buổi trưa tàu nhổ neo, giấy tờ ghi đúng khối lượng từng bao. Ông Edmund mở một cuốn sổ mới, và số nào ông cũng ghi hai lần.

::: {.verse}
**Đọc ngang, đọc dọc**

| Mỗi hàng là một đường dài,
| Cặp nào khớp phiếu chẳng ngoài đường đâu.
| Hai đường khác hướng gặp nhau,
| Điểm chung duy nhất là câu trả lời.
| Mỗi bao một mũi tên thôi,
| Sáu trà, bốn quế, tới nơi hẹn rồi.
| Bảng con hai lối đọc chơi:
| Ngang ra đường kẻ, dọc trồi mũi tên.
:::

Dưới mảnh giấy ấy còn một mảnh nữa, ghi tới ba loại bao. Nhìn hình vẽ trong không gian mà đọc ra con số thì khó, còn bốn loại bao thì chẳng có hình nào để vẽ. Có cách nào tìm ra đáp số mà không cần vẽ gì cả không?

## Bí mật toán học

> **Hệ $m$ phương trình tuyến tính** với các ẩn $x_1,\dots,x_n$ là
>
> $$a_{i1}x_1+a_{i2}x_2+\cdots+a_{in}x_n=b_i\qquad(i=1,\dots,m).$$
>
> **Dạng ma trận:** $A\mathbf x=\mathbf b$. Ma trận $A$ có số $a_{ij}$ ở hàng $i$, cột $j$.
>
> **Bức tranh theo hàng:** nếu $n=2$ và các hệ số của một hàng (những số đứng trước ẩn) không cùng bằng $0$, hàng ấy là một đường thẳng. Nếu $n=3$, đó là một mặt phẳng. Nghiệm là điểm nằm trên tất cả.
>
> **Bức tranh theo cột:** $x_1\mathbf a_1+x_2\mathbf a_2+\cdots+x_n\mathbf a_n=\mathbf b$, trong đó $\mathbf a_j$ là cột $j$ của $A$. Hệ có nghiệm khi và chỉ khi $\mathbf b$ là một tổ hợp tuyến tính của các cột.

Số $a_{ij}$ mang hai con số nhỏ ở chân. Con số đầu cho biết phương trình thứ mấy, con số sau cho biết ẩn thứ mấy. Trong mảnh giấy của ông Edmund, $a_{21}=2$: ở lần cân thứ hai có hai bao thuộc loại thứ nhất.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hệ phương trình và nghiệm | Một cặp số khớp cả hai lần cân | Nói nhiều điều cùng một lúc |
| Bức tranh theo hàng | Hai vạch phấn và một cú cụng trán | Xem có nghiệm không, có mấy nghiệm |
| Bức tranh theo cột | Sáu bước trà, bốn bước quế | Xem kết quả nào có thể đạt được |
| Dạng ma trận | Một bảng số, đọc ngang hoặc đọc dọc | Viết gọn một hệ lớn |
| Tuyến tính | Ki-lô-gam nào cũng thêm cùng một mũi tên | Biết khi nào được dùng đường thẳng và mũi tên |

## Thử nghĩ xem

1. Ông Edmund phát hiện lần cân thứ nhất là $11$ ki-lô-gam chứ không phải $10$. Đường nào trong Hình 3 phải dời đi? Khối lượng bao trà thay đổi, hay bao quế, hay cả hai?
2. Trong bức tranh theo cột, nếu Alice đi hết các mũi tên quế trước rồi mới đến các mũi tên trà thì cô có tới đích không?
3. Có thêm lần cân thứ ba: $2$ bao trà và $3$ bao quế nặng $25$ ki-lô-gam. Bây giờ bức tranh theo hàng trông thế nào?

::: {.answers}
**Lời giải.** 1. Chỉ đường của Oliver dời lên một bước. Giao điểm trượt dọc theo đường của Alice đến $(5;6)$, nên cả hai khối lượng đều đổi, dù chỉ sai một con số. 2. Có. Cô đi qua những chỗ khác, nhưng cộng các mũi tên theo thứ tự nào thì tổng vẫn vậy. 3. Đường thứ ba không đi qua $(6;4)$, vì $2\cdot6+3\cdot4=24$. Vậy không có điểm nào nằm trên cả ba đường, và hệ vô nghiệm. Ít nhất một lần cân đã sai, nhưng hệ không cho biết là lần nào.
:::

## Ghi chú lịch sử

**Quả cân trong hầm.** Suốt hơn một trăm năm, trên đời có một vật nặng đúng một ki-lô-gam, vì người ta định nghĩa ki-lô-gam chính là khối lượng của vật ấy. Đó là một khối trụ nhỏ, nhẵn bóng, bằng platin và iridi, đúc năm 1879, cất trong một căn hầm ba lần khóa ở ngoại ô Paris. Người ta gọi nó là *Le Grand K*, nghĩa là K Lớn. Mọi quả cân khác đều phải so với nó. Tháng 11 năm 2018, giới khoa học quốc tế biểu quyết định nghĩa lại ki-lô-gam mà không cần đến nó nữa. Chừng nào định nghĩa cũ còn hiệu lực, chiếc cân nào cũng trả lời cho cùng một ẩn số: vật này nặng gấp mấy lần K Lớn?

*Nguồn: "Kilogram: Introduction", National Institute of Standards and Technology.*

**Hai vạch cho chữ "bằng".** Dấu $=$ được in lần đầu năm 1557, trong cuốn *The Whetstone of Witte* của Robert Recorde. Ông chọn hai đoạn thẳng song song dài bằng nhau, vì theo ông, không có hai vật nào bằng nhau hơn thế. Hai vạch của ông dài hơn dấu bằng ngày nay. Mãi đến năm 1618, dấu ấy mới lại xuất hiện trên sách in.

*Nguồn: J. Miller, "Earliest Uses of Symbols of Relation", MacTutor.*
