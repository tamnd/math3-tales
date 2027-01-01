---
title: Chung một nan mành
form: 2
quote: "Xô: một cái. Ai đếm ra ba là đã đứng trong hơi nước quá lâu."
by: "Sổ kê đồ nghề của người đốt lò, ghi hôm thứ hai"
---

Bà Gessolk, người đốt lò, vừa mất hai cái xô đựng than, mà mất ngay sau lưng cái thứ ba.

Gian lò hơi của Xưởng Tối nằm sâu dưới Thung Lũng Động Cơ. Hơi nước ở đây dày đến mức chẳng ai nhìn thẳng vào một vật nào. Cuối gian có ngọn đèn chụp kính dày, rọi hết ánh sáng về một hướng dọc theo sàn. Đầu gian bên này treo một tấm mành, mỗi nan có đánh số. Bà Gessolk ngồi sau mành, tay cầm cái muôi, nhìn bóng mà biết đồ. Sáng thứ hai hôm ấy bà thấy một cái bóng trên nan số 1, và bà ghi vào sổ: một cái xô.

Nhưng chính tay Oliver đã đặt ba cái xô xuống đó. Cậu đi vào làn hơi, sờ từng cái, đếm to thành tiếng. Rồi cậu quay ra sau mành đếm lại, và chỉ đếm được một.

Ba vật trên sàn sao lại thành một vật trên mành? Tấm mành đã bỏ qua cái gì?

## Nhìn sàn nhà từ trên xuống

Trên sàn, ngay chân tấm mành, có đóng một chiếc đinh đồng. Từ chiếc đinh, ta đếm bước: trước hết là $x$ bước ra xa tấm mành, sau đó là $y$ bước đi dọc theo mành. Ba cái xô đặt ở $(1,1)$, $(3,2)$ và $(5,3)$. Ánh sáng chiếu từ phía đối diện tới. Cứ tiến $2$ bước về phía mành thì nó lệch sang bên $1$ bước.

![Hình 1. Sàn gian lò nhìn từ trên xuống. Mỗi số ở mép trái là một nan mành. Vệt sáng đi qua ba cái xô kết thúc ở nan 1.](figs/01-vi.svg)

Ta đi theo ánh sáng từ cái xô ở $(5,3)$. Hai bước về phía mành, một bước sang bên, thế là tới $(3,2)$, đúng chỗ cái xô thứ hai. Lại hai bước và một bước nữa, tới $(1,1)$, chỗ cái xô gần mành nhất. Từ đây đến mành chỉ còn một bước, nên ánh sáng lệch thêm nửa bước. Nó chạm mành ở chỗ cách chiếc đinh nửa bước. Các nan cách nhau nửa bước, vậy đó là nan 1.

Chỗ nào trên sàn cũng tính được như vậy, và có một cách viết ngắn gọn. Muốn tới mành, ánh sáng phải đi $x$ bước, dọc đường nó lệch sang bên $\frac x2$ bước. Vậy nó chạm mành ở chỗ cách chiếc đinh $y-\frac x2$ bước. Mỗi bước có hai nan, nên đó là nan mang số $2y-x$.

| Vật | Chỗ đứng | $2y-x$ | Nan |
|---|---|---:|---:|
| Xô thứ nhất | $(1,1)$ | $2-1$ | 1 |
| Xô thứ hai | $(3,2)$ | $4-3$ | 1 |
| Xô thứ ba | $(5,3)$ | $6-5$ | 1 |
| Con mèo Euclid | $(2,2)$ | $4-2$ | 2 |
| Cái ghế đẩu | $(0,2)$ | $4-0$ | 4 |
| Chiếc đinh đồng | $(0,0)$ | $0-0$ | 0 |

Giữa hai nan, ta hình dung còn những nan khác, mảnh bao nhiêu tùy ý, để chỗ nào trên sàn cũng có nan của mình. Sàn nhà thì cứ coi như rộng mãi, cần đến đâu có đến đó.

## Ta hẹn nhau bỏ qua những khác biệt nào?

Bà Gessolk nhờ cô bé Alice tìm xem ba cái xô có gì chung. Alice không nhìn mấy cái xô. Cô nhìn quãng đường từ cái nọ sang cái kia:

$$(3,2)-(1,1)=(2,1),\qquad(5,3)-(1,1)=(4,2)$$

Hiệu thứ hai gấp đôi hiệu thứ nhất, và cả hai đều nằm dọc theo ánh sáng. Dời một cái xô đi $(2,1)$, hoặc đi một bội bất kỳ của $(2,1)$, thì bóng vẫn ở yên chỗ cũ. Nhìn vào con số $2y-x$ là hiểu: $y$ tăng $1$ thì được thêm $2$, còn $x$ tăng $2$ thì lại mất đúng $2$ ấy.

Chiều ngược lại cũng đúng. Giả sử hai chỗ có chung một nan, và từ chỗ này sang chỗ kia phải đi $(a,b)$. Khi đó $2b-a=0$, tức $a=2b$, nên quãng đường ấy là $(2b,b)=b\,(2,1)$. Như thế, tấm mành bỏ qua đúng những bội của $(2,1)$, ngoài ra không bỏ qua khác biệt nào khác. Ta đặt tên cho chúng:

$$W=\{t\,(2,1): t\in\mathbb R\}$$

Dòng này đọc là "mọi vector $t\,(2,1)$, với $t$ là số thực bất kỳ". Cặp ngoặc nhọn chứa một tập hợp, còn dấu $\in$ đọc là "thuộc". $W$ chính là vệt sáng đi qua chiếc đinh. Đó là một không gian con, như trong Chương 4 của cuốn sách đầu tiên: có chứa $(0,0)$, và cộng hay co giãn bên trong thì không bao giờ ra ngoài.

Có thể coi tấm mành là một lời hẹn. Những ai ngồi sau mành đã hẹn nhau bỏ qua những khác biệt thuộc $W$. Mọi khác biệt còn lại vẫn nguyên đó. Con mèo chỉ cách cái xô thứ nhất một bước theo mỗi chiều, nhưng $(1,1)$ không phải là bội của $(2,1)$, cho nên mèo có cái bóng riêng.

## Ba tấm nhãn, một đường thẳng

Oliver muốn lấy phấn ra cho rõ trắng đen. Cậu vẽ lên sàn đường thẳng gồm mọi chỗ nằm ngay trước hoặc ngay sau cái xô ở $(1,1)$, dọc theo tia sáng. Muốn có đường này thì xuất phát từ $(1,1)$ rồi cộng thêm lần lượt mọi thứ trong $W$:

$$(1,1)+W=\{(1,1)+t\,(2,1): t\in\mathbb R\}$$

Với $t=1$ ta được $(3,2)$, với $t=\frac12$ được $(2,\frac32)$. Với $t=-1$ ta được $(-1,0)$, một chỗ nằm sau tấm mành, vì đường thẳng không dừng lại ở mành. Một tập hợp như thế gọi là một **lớp kề** của $W$. Ta đọc là "một, một cộng $W$", và ý muốn nói cả đường thẳng, không phải một điểm.

Rồi cậu viết nhãn thứ hai cho cái xô thứ hai, $(3,2)+W$, và nhãn thứ ba cho cái thứ ba, $(5,3)+W$. Tay cầm hai tấm nhãn, cậu đi tới đi lui tìm hai đường thẳng ứng với chúng. Nhưng từ $(3,2)$, lấy $t=-1$ thì về $(1,1)$, lấy $t=1$ thì tới $(5,3)$, đi tiếp nữa cũng chỉ gặp lại những chỗ lúc nãy. Trên sàn có một đường thẳng, và cuối cùng cả ba tấm nhãn đều nằm trên đó.

![Hình 2. Một đường thẳng mang ba cái tên. Hai mũi tên là hai hiệu, và cả hai đều nằm dọc theo ánh sáng.](figs/02-vi.svg)

Điểm được ghi trong tên gọi là **phần tử đại diện**. Nó thay mặt cho cả đường thẳng, và điểm nào khác trên đường ấy cũng làm được việc này. Khi nào hai cái tên chỉ cùng một đường? Không cần so từng điểm, chỉ cần một phép trừ: $u+W$ và $v+W$ là cùng một lớp kề khi và chỉ khi $u-v$ thuộc $W$.

Lý do như sau. Giả sử $u-v$ là một vector $w$ của $W$, tức $u=v+w$. Mỗi điểm của $u+W$ có dạng $u+w'$ với $w'$ thuộc $W$, mà $u+w'=v+(w+w')$. Vì $w+w'$ vẫn thuộc $W$, điểm ấy cũng thuộc $v+W$. Đi từ $v$ sang $u$ cũng vậy, vì $v=u-w$. Thế là hai đường có cùng các điểm. Bây giờ tới chiều kia: nếu hai đường là một thì $u$, vốn nằm trên đường của chính nó, cũng nằm trên $v+W$. Vậy $u=v+w$, và $u-v=w$ thuộc $W$.

::: {.verse}
**Một cái bóng**

| Ba xô đứng giữa làn hơi,
| Lên mành chỉ một bóng rơi, một hình.
| Đẩy theo ánh sáng: lặng thinh,
| Bóng kia vẫn đậu nan mình, chẳng đi.
| Đẩy ngang nửa bước: khó gì,
| Bóng sang nan khác tức thì, thấy chưa?
:::

## Không kẽ hở, không cắt nhau

Hai vệt sáng khác nhau có thể đi qua chung một điểm không? Giả sử $p$ nằm trên $u+W$ và cũng nằm trên $v+W$. Khi đó $p=u+w$ và $p=v+w'$, với $w$ và $w'$ thuộc $W$. Vậy $u+w=v+w'$, suy ra $u-v=w'-w$. Hiệu này lại thuộc $W$, nên theo phép thử ở trên, hai lớp kề là một. Nói cách khác, hai lớp kề hoặc trùng nhau, hoặc không có điểm chung.

Cũng không điểm nào bị bỏ sót, vì mỗi $v$ đều nằm trên lớp kề $v+W$ của chính nó: cứ lấy $w=0$. Cả sàn nhà được kẻ dòng như một trang vở tập viết. Mỗi chỗ nằm trên đúng một dòng, và mỗi dòng có nan của mình.

![Hình 3. Sàn nhà được kẻ bằng các lớp kề, số của mỗi lớp ghi ở nan bên trái. Đường đậm đi qua chiếc đinh, và đó chính là W.](figs/03-vi.svg)

Ai đã đọc cuốn sách về tập hợp thì biết tên chung của chuyện này. Một quan hệ như "có chung bóng với" là quan hệ tương đương nếu nó giữ ba quy tắc, và khi ấy nó chia tất cả thành những lớp không chồng lên nhau. Ở đây các lớp là các lớp kề, và mỗi quy tắc có được là nhờ một tính chất của $W$:

| Điều ta chờ đợi ở "chung bóng" | Hiệu | $W$ phải làm được gì |
|---|---|---|
| $u$ chung bóng với chính nó | $u-u=0$ | chứa $0$ |
| $u$ chung bóng với $v$ thì $v$ chung bóng với $u$ | $v-u=-(u-v)$ | chứa vector đối |
| $u$ đi với $v$, $v$ đi với $p$ thì $u$ đi với $p$ | $u-p=(u-v)+(v-p)$ | chứa tổng |

Oliver đề nghị một tấm mành dễ tính hơn. Theo cậu, hai cái bóng cách nhau chưa tới một nan thì cứ coi là một. Alice vẽ ba cái bóng, ở $0$, ở $0{,}6$ và ở $1{,}2$. Theo luật của Oliver, bóng đầu giống bóng giữa, bóng giữa giống bóng cuối. Nhưng từ bóng đầu tới bóng cuối là $1{,}2$, nên hai bóng này lại khác nhau. Quy tắc thứ ba hỏng, và chẳng ai nói được nhóm này hết ở đâu, nhóm kia bắt đầu từ đâu.

![Hình 4. Quan hệ "gần giống" không truyền tiếp được (không bắc cầu). Hai bóng cạnh nhau thì đủ gần, còn hai bóng ở hai đầu thì không.](figs/04-vi.svg)

## Bạn đã gặp chúng rồi

Còn một cái bẫy. Vệt sáng trông giống không gian con, nhưng nói chung thì không phải. Ta cộng hai điểm của nó, $(1,1)+(3,2)=(4,3)$, rồi xem nan: $6-4=2$. Tổng đã ra khỏi đường thẳng. Cũng có thể hỏi về vector $0$, thứ mà không gian con nào cũng phải chứa. Nếu $0=v+w$ với $w$ thuộc $W$ thì $v=-w$ thuộc $W$, và lớp kề $v+W$ chính là $W$. Vậy trong tất cả các lớp kề, chỉ riêng $W$ là không gian con. Mỗi lớp kề là một không gian con có thể đã bị đẩy sang một bên, và tên chung của những tập hợp như thế là **không gian con afin**.

Đường thẳng của chúng ta cũng là tập hợp mọi nghiệm của phương trình $2y-x=1$. Ở Chương 6 của cuốn sách đầu tiên, mọi nghiệm của một hệ tuyến tính là một nghiệm cộng với tất cả những gì bị ma trận đưa về vector $0$. Tập hợp như thế là một lớp kề.

Với ba con số cũng vậy. Ba bao than nặng $x$, $y$ và $z$ tạ, cả thảy là $3$ tạ. Ta cho phép cả số âm: bao nặng $-2$ tạ là bao than mà người ta còn nợ mình. Một nghiệm là $(1,1,1)$, một nghiệm khác là $(3,0,0)$. Hiệu của chúng là $(2,-1,-1)$, có tổng các số bằng $0$. Lần này $W$ là mặt phẳng gồm mọi bộ số có tổng bằng $0$. Các lớp kề của nó cũng là mặt phẳng, tấm nọ sau tấm kia như những tờ giấy trong một xấp, mỗi tờ ứng với một tổng khối lượng.

![Hình 5. Ba lớp kề trong không gian: những bộ số có tổng bằng 1, 2 và 3. Hình chỉ vẽ phần không có số âm. Các mặt phẳng còn kéo ra mọi phía và không bao giờ gặp nhau. Cả hai điểm được đánh dấu đều nằm trên mặt có tổng bằng 3, phía trước hai mặt kia.](figs/05-vi.svg)

Vector cũng có thể là hàm số. Những hàm số có đạo hàm $2x$ là $x^2$, $x^2+3$, $x^2-7$ và nhiều nữa. Ở trường người ta viết $x^2+C$. Thứ mà ta hẹn nhau bỏ qua ở đây là hằng số.

| Ở đâu | Thứ ta bỏ qua: $W$ | Một lớp kề |
|---|---|---|
| Sàn nhà | các bội của $(2,1)$ | đường thẳng của ba cái xô |
| Ba bao than | những bộ số có tổng bằng $0$ | mọi bộ số có tổng bằng $3$ |
| Hàm số có đạo hàm $2x$ | các hằng số | $x^2+C$ |

## Con đường đã đi

![Hình 6. Từ ba cái xô đến sàn nhà kẻ dòng.](figs/06-vi.svg)

Chiều tối bà Gessolk sửa lại sổ. Một cái bóng, bà ghi, sau lưng nó là cả một đường thẳng.

Rồi bà giơ hai mảnh giấy lên trước đèn. Mảnh thứ nhất ghi "một quãng đường tới nan 1", mảnh kia ghi "một quãng đường tới nan 4", chẳng mảnh nào nói rõ tới chỗ nào. "Mai hai cháu đi nối hai quãng này với nhau," bà bảo. "Rồi cho bà biết số nan." Chỉ biết hai cái bóng thì có cộng được hai cái bóng không?

## Bí mật toán học

> **Định nghĩa.** Cho $W$ là không gian con của không gian vector $V$ trên trường $F$, và $v\in V$. Lớp kề của $v$ là $v+W=\{v+w: w\in W\}$. Mỗi phần tử của nó gọi là một phần tử đại diện.
>
> **Phép thử.** $u+W=v+W$ khi và chỉ khi $u-v\in W$, và điều này cũng có nghĩa là $u\in v+W$.
>
> **Phân hoạch.** Hai lớp kề của $W$ hoặc bằng nhau, hoặc không có phần tử chung, và mỗi vector của $V$ thuộc đúng một lớp kề. Quan hệ "$u-v\in W$" là một quan hệ tương đương, các lớp tương đương chính là các lớp kề.
>
> **Có phải không gian con không.** Lớp kề $v+W$ là không gian con chỉ khi $v\in W$, và khi ấy nó là $W$.

Trong khung không có chỗ nào đòi hỏi số thực hay số chiều hữu hạn. Mọi điều đều đúng trên trường bất kỳ, kể cả khi không gian có vô hạn chiều.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $W$ | Vệt sáng đi qua chiếc đinh | Nói rõ khác biệt nào không tính |
| Lớp kề $v+W$ | Mọi thứ có chung một bóng | Coi nhiều vật là một |
| Phần tử đại diện | Một cái xô thay mặt cả đường thẳng | Đặt tên cho đường thẳng |
| Phép thử $u-v\in W$ | Một quãng dọc theo ánh sáng | So hai đường bằng một phép trừ |
| Phân hoạch | Sàn nhà kẻ dòng như trang vở | Biết mỗi vật có đúng một lớp |
| Không gian con afin | Một vệt sáng, qua đinh hay không cũng được | Tả mọi nghiệm cùng một lúc |

## Thử nghĩ xem

1. Bây giờ cho $W$ là đường thẳng gồm mọi bội của $(1,2)$. Trong hai điểm $(5,5)$ và $(4,4)$, điểm nào thuộc $(3,1)+W$?
2. Có người xoay ngọn đèn cho ánh sáng chạy dọc theo tấm mành, theo hướng $(0,1)$. Các lớp kề của $W$ mới là gì? Mỗi lớp kề có còn bóng trên mành không?
3. Bốn công tắc, mỗi cái tắt ($0$) hoặc bật ($1$), và ta tính như trên mặt đồng hồ hai giờ, nghĩa là $1+1=0$. Cho $W$ gồm $0000$, $1100$, $0011$ và $1111$. Lớp kề của $1000$ gồm những bộ số nào? Có bao nhiêu lớp kề?

::: {.answers}
**Lời giải.** 1. Hai hiệu là $(2,4)$ và $(1,3)$. Hiệu đầu là $2\,(1,2)$, nên $(5,5)$ thuộc lớp kề ấy. Hiệu sau không phải là bội của $(1,2)$, nên $(4,4)$ không thuộc. 2. Đó là những đường thẳng $x=c$ chạy dọc theo mành. Ánh sáng không tới mành nữa nên chẳng có bóng nào. Các lớp kề thì vẫn có đủ. Tấm mành chỉ là một cách để nhìn chúng. 3. Cộng $1000$ vào cả bốn bộ: $1000$, $0100$, $1011$ và $0111$. Có $16$ bộ số, mỗi lớp kề có $4$ bộ, không lớp nào chồng lên lớp nào. Vậy có $4$ lớp kề.
:::

## Ghi chú lịch sử

**Tên mới và dấu mới.** Năm 1801, Carl Friedrich Gauss mở đầu cuốn *Disquisitiones arithmeticae* bằng một lời hẹn giống như ở tấm mành. Nếu hiệu của $b$ và $c$ chia hết cho $a$ thì $b$ và $c$ được gọi là đồng dư, còn $a$ gọi là môđun. Chẳng hạn $-16$ và $9$ đi với nhau theo môđun $5$, vì chúng cách nhau $25$. Ông dùng dấu $\equiv$ để viết điều đó. Một nhà phê bình trên tờ *Monthly Review* thì không vui. Năm 1808, người này ước gì Gauss "đừng sa vào việc bày ra tên mới và dấu mới", vì chúng làm người đọc thêm nhọc. Dấu ấy đến nay vẫn dùng, và các lớp kề trong truyện này cũng dựa trên ý ấy, với một không gian con ở chỗ của môđun.

*Nguồn: Jeff Miller và các cộng tác viên, "Earliest Known Uses of Some of the Words of Mathematics (C)", mục "Congruent", MacTutor History of Mathematics Archive.*
