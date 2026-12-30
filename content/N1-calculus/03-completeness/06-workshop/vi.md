---
title: Căn bếp trên âu thứ mười một
form: 2
quote: "Cứ rung chuông thoải mái. Đã ngủ được trên âu thứ mười một thì còn gì mà không ngủ nổi."
by: "Ông Kolumm, nói vọng qua cửa phòng ngủ"
---

Ông Kolumm đang ngủ. Trên bàn bếp có ba cái nĩa đồng, cái chuông, một cỗ bài và một dải giấy ông cắt ra từ tờ đơn cũ. Miếng pho mát nằm trên kệ, khô ráo. Ai ghé vào cũng được thử, chỉ xin nhớ để cái chuông lại chỗ cũ.

## Phòng thí nghiệm

### 1. Cái nĩa của người giữ âu

Cái nĩa chỉ hỏi một điều: hai vạch có gần nhau hơn khoảng cách giữa hai răng nĩa không? Người rung chuông là bạn. *Hãy tìm hồi chuông sớm nhất mà từ đó trở đi, nĩa vừa với hai vạch bất kỳ*, tính cả vạch của chính hồi ấy. Có ba âu để thử. Ở âu thứ nhất, hồi chuông $n$ thêm vào $\frac1{n^2}$ mét. Ở âu thứ tám, $\frac1n$ mét nước lần lượt vào rồi ra. Ở âu thứ chín, lần nào cũng thêm $\frac1n$.

Hãy đoán trước: với nĩa một xentimét, âu nào phải chờ lâu nhất?

::: {.play #keepers-fork}
![](figs/01-vi.svg)

**Từ hồi chuông nào thì nĩa vừa?** Chọn một âu và một cái nĩa, rồi dời hồi chuông. Răng dưới của nĩa luôn đặt ở vạch thấp nhất còn chưa đến.

Không có máy thì làm trên giấy. Dùng máy tính bỏ túi, viết các vạch của âu thứ tám thành một cột: $1$; $0{,}5$; $0{,}833$; $0{,}583$ và tiếp nữa. Cắt một khe dài $10$ xentimét trên miếng bìa, vẽ bức tường đúng cỡ thật lên cuộn giấy dán tường, rồi áp miếng bìa vào các vạch về sau.
:::

Đây là kết quả. Đoán xong hãy đọc.

| Âu | Nĩa 50 cm | Nĩa 10 cm | Nĩa 1 cm |
|---|---:|---:|---:|
| Âu thứ nhất | hồi 2 | hồi 10 | hồi 100 |
| Âu thứ tám | hồi 2 | hồi 10 | hồi 100 |
| Âu thứ chín | không bao giờ | không bao giờ | không bao giờ |

Hai hàng đầu giống hệt nhau, dù nước ở âu thứ nhất nhích dần lên còn nước ở âu thứ tám thì lên xuống. Đó không phải là tình cờ. Ở âu thứ tám, cặp xa nhau nhất là hai vạch liền nhau, và từ hồi $n$ trở đi chúng cách nhau $\frac1{n+1}$. Ở âu thứ nhất, ta xét toàn bộ phần nước còn chưa đến sau hồi $n$. Phần nước của hồi $k$ nhỏ hơn $\frac1{(k-1)k}$, tức là $\frac1{k-1}-\frac1k$. Cộng các hiệu này lại thì mọi thứ ở giữa triệt tiêu, chỉ còn $\frac1n$. Làm tương tự, ta thấy phần còn chưa đến lớn hơn $\frac1{n+1}$. Vậy ở hồi $9$ phần ấy vẫn còn hơn $\frac1{10}$, sang hồi $10$ thì ít hơn.

Ở âu thứ chín, thanh trượt đã hết mà nĩa vẫn chưa vừa. Có thanh dài hơn cũng vô ích. Từ hồi $n$ đến hồi $2n$ có $n$ phần nước, mỗi phần ít nhất là $\frac1{2n}$, nên vạch $n$ và vạch $2n$ cách nhau ít nhất nửa mét. Điều này không thanh trượt nào cho thấy được. Phải có chứng minh.

### 2. Mười lá bài xếp hàng

Lấy các lá bài từ át đến mười, át tính là $1$. Xào lên rồi xếp thành một hàng. Bây giờ hãy tìm bốn lá *tăng dần* từ trái sang phải, hoặc bốn lá *giảm dần*. Bốn lá ấy không cần nằm sát nhau. Cứ xào lại bao nhiêu lần tùy thích. Bạn có xếp được mười lá sao cho không có cả bốn lá tăng lẫn bốn lá giảm không?

![Hình 1. Các lá xanh 1, 2, 6, 8 tăng dần. Dưới mỗi lá ghi dãy tăng và dãy giảm kết thúc ở đó có thể dài đến đâu.](figs/02-vi.svg)

Không xếp được đâu, và hai con số nhỏ dưới mỗi lá cho biết lý do. Số thứ nhất là độ dài lớn nhất của một dãy tăng kết thúc ở lá này, số thứ hai cũng như thế với dãy giảm. *Hai lá khác nhau không bao giờ có cùng một cặp số.* Nếu lá đứng sau lớn hơn, ta nối được nó vào mọi dãy tăng kết thúc ở lá đứng trước, nên số thứ nhất của nó lớn hơn. Nếu nó nhỏ hơn thì số thứ hai của nó lớn hơn. Giả sử không có dãy nào dài quá ba lá. Khi đó chỉ dùng được các số $1$, $2$ và $3$, tức là có $3\cdot3=9$ cặp. Mười lá bài thì cần mười cặp.

Với chín lá thì còn thoát được: $3,2,1,6,5,4,9,8,7$. Con hải âu cũng từng làm như vậy, với một danh sách dài vô tận. Ở đó các chỗ canh cho ta một phần vô tận chỉ đi về một phía. Mười lá bài là một mẩu nhỏ của chuyện ấy, vừa đủ để cầm trong tay.

### 3. Một phần ba không cần thước

Cắt một dải giấy dài $30$ xentimét. Có người muốn chia nó thành ba phần bằng nhau. Hãy đánh dấu một phần ba đầu tiên bằng mắt, và cố ý đoán cho dở, chẳng hạn ở $14$ xentimét. Rồi làm như sau:

1. Gấp đầu *phải* vào đúng dấu của bạn, miết xuống, mở ra. Ta được một nếp gấp.
2. Gấp đầu *trái* vào nếp gấp ấy, miết xuống, mở ra. Ta được một dấu mới.
3. Quên dấu cũ đi và làm lại từ đầu với dấu mới.

![Hình 2. Ba lượt gấp, bắt đầu từ một lần đoán dở. Nếp gấp vẽ nét đứt chỉ để làm mốc.](figs/03-vi.svg)

| Lượt | Dấu trước đó (cm) | Nếp gấp làm mốc (cm) | Dấu mới (cm) | Còn sai (cm) |
|---:|---:|---:|---:|---:|
| 1 | 14 | 22 | 11 | 1 |
| 2 | 11 | 20,5 | 10,25 | 0,25 |
| 3 | 10,25 | 20,125 | 10,0625 | 0,0625 |

Sau ba lượt, sai số chưa tới một milimét, mà chẳng ai phải đo đạc gì. Lần gấp đầu tìm điểm chính giữa dấu $m$ và $30$, lần gấp sau chia đôi độ dài ấy, nên dấu mới là $\frac{m+30}4$. Các dấu giảm dần và luôn ở trên $10$. Vậy chúng có giới hạn $L$, theo định lý của âu thứ nhất. Và cũng như với cạnh của tấm vải vuông, giới hạn phải tuân theo chính quy tắc ấy: $L=\frac{L+30}4$, từ đó $L=10$. Hãy làm lại, lần này đoán $5$. Bây giờ các dấu đi thế nào?

## Câu đố

Mấy câu đầu dễ. Đến hai câu cuối thì nên pha một tách trà.

1. Một âu được thêm $\frac12$, $\frac14$, $\frac18$ mét và cứ thế tiếp tục. Sau hồi $n$ còn thiếu bao nhiêu thì đầy một mét? Từ hồi nào thì nĩa một xentimét vừa?
2. Với mỗi trường hợp, hãy nêu một danh sách, hoặc cho biết vì sao không có. (a) Bị chặn nhưng không có giới hạn. (b) Có giới hạn nhưng không tăng cũng không giảm. (c) Tăng và bị chặn nhưng không có giới hạn.
3. $\left(1+\frac1n\right)^{n+5}$ và $\left(1+\frac1{2n}\right)^{2n}$ tiến về đâu? Không cần máy tính.
4. Một danh sách có các vạch ở $\sqrt n$. Chứng minh rằng các bước rồi sẽ nhỏ hơn mọi cái nĩa. Danh sách có hội tụ không?
5. Trong một danh sách, các hồi chẵn tiến về số $A$, các hồi lẻ tiến về số $B$, và các hồi $3,6,9,\dots$ cũng tiến về một số nào đó. Chứng minh rằng cả danh sách hội tụ.
6. Tìm một danh sách sao cho *mọi* số từ $0$ đến $1$ đều là chỗ mà một phần nào đó của danh sách đi tới. Giới hạn trên và giới hạn dưới của nó là bao nhiêu?
7. Hai âu nước không yên cùng chảy vào một bể, và các vạch của chúng được cộng lại. Chứng minh rằng giới hạn trên của tổng không vượt quá tổng của hai giới hạn trên. Tìm một ví dụ mà nó nhỏ hơn hẳn.
8. Một danh sách bắt đầu bằng $1$, và số tiếp theo luôn là $1+\frac1{\text{số vừa rồi}}$. Vậy ta có $1,2,\frac32,\frac53,\frac85$. Danh sách nhảy lên nhảy xuống. Chứng minh rằng mỗi bước dài nhiều nhất bằng nửa bước trước. Nó đi về đâu?

::: {.answers}
**Lời giải.**

1. Còn thiếu $\frac1{2^n}$. Nĩa vừa từ hồi $7$, vì khi đó phần nước còn chưa đến ít hơn $\frac1{128}$ mét. Ở hồi $6$ con số là $\frac1{64}$, khoảng $1{,}6$ xentimét, vẫn quá nhiều.
2. (a) Âu thứ mười một, hoặc đơn giản là $1,-1,1,-1$ và cứ thế. (b) Âu thứ tám. (c) Không có. Đó chính là định lý của âu thứ nhất.
3. Cả hai tiến về $e$. Biểu thức đầu là $\left(1+\frac1n\right)^n$ nhân với năm thừa số đều tiến về $1$. Biểu thức sau là phần gồm các hồi chẵn trong danh sách của âu thứ hai, mà cả danh sách đi đâu thì mỗi phần đi đó.
4. Ta có $\sqrt{n+1}-\sqrt n=\frac1{\sqrt{n+1}+\sqrt n}$, và số này tiến về $0$. Nhưng vạch $n$ và vạch $4n$ cách nhau $\sqrt n$, nên không cái nĩa nào vừa. Danh sách vượt mọi độ cao.
5. Các hồi $6,12,18,\dots$ vừa là hồi chẵn vừa chia hết cho ba, nên các hồi chia hết cho ba tiến về $A$. Các hồi $3,9,15,\dots$ là hồi lẻ và cũng chia hết cho ba, nên các hồi chia hết cho ba tiến về $B$. Do đó $A=B$. Từ một hồi nào đó trở đi, cả vạch chẵn lẫn vạch lẻ đều ở gần số ấy, tức là mọi vạch đều ở gần.
6. Đi từ $0$ đến $1$ bằng các bước $\frac12$, rồi bằng các bước $\frac13$, rồi $\frac14$ và cứ thế: $0,\frac12,1,0,\frac13,\frac23,1,0,\frac14$. Trong lượt đi bằng các bước $\frac1k$, số nào cho trước cũng có một vạch cách nó nhiều nhất $\frac1k$. Hai số cần tìm là $1$ và $0$.
7. Gọi $A$ và $B$ là hai giới hạn trên. Từ một hồi nào đó, các vạch nằm dưới $A+\varepsilon$ và $B+\varepsilon$, nên tổng nằm dưới $A+B+2\varepsilon$, với mỗi $\varepsilon$. Với $1,-1,1,-1$ và $-1,1,-1,1$ thì tổng luôn bằng $0$, còn $A+B=2$.
8. Mọi số đều ít nhất bằng $1$. Nếu sau $a$ là $b=1+\frac1a$ thì $ab=a+1\ge2$. Bước kế tiếp dài $\left|\frac1b-\frac1a\right|=\frac{|a-b|}{ab}$, nhiều nhất bằng nửa $|a-b|$. Vậy đây là dãy Cauchy, có giới hạn $L$, và từ $L=1+\frac1L$ ta được $L=\frac{1+\sqrt5}2$, khoảng $1{,}618$.
:::

## Sổ tay của cả chương

| Câu hỏi | Trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Nước chỉ dâng thì có dừng không? | Có, nếu bị chặn. Giới hạn là cận trên đúng | Không có tường thì nước vượt mọi độ cao |
| $e$ là gì? | Giới hạn của $\left(1+\frac1n\right)^n$, khoảng $2{,}718$ | Cơ số tiến về $1$, nhưng số mũ cũng lớn lên |
| Dãy nhảy lung tung mà không rời bức tường. Còn lại gì? | Một phần của nó hội tụ (Bolzano và Weierstrass) | Có thể có nhiều chỗ như thế |
| Chưa biết giới hạn thì làm sao thấy là có? | Hai vạch bất kỳ đến muộn đều gần nhau (Cauchy) | Xét mọi cặp đến muộn, đừng chỉ xét hai vạch liền nhau |
| Dãy không bao giờ yên. Nói được gì? | $\limsup$ và $\liminf$, thói quen cao nhất và thấp nhất | Thói quen không phải là kỷ lục |
| Khi nào thì rốt cuộc nó vẫn yên? | Khi hai số ấy là một | |

Mọi câu trả lời này đứng trên cùng một nền. Tập số thực không có kẽ hở, nên mỗi tập hợp bị chặn đều có cận trên đúng. Trên một bức tường chỉ toàn phân số thì hàng thứ nhất, hàng thứ ba và hàng thứ tư đều sai.

::: {.verse}
**Khi ông giữ âu ngủ**

| Nước dâng mà chẳng tràn bờ
| Thì rồi cũng đứng, chỉ chờ đấy thôi.
| Hải âu giữ mãi tường vôi,
| Thế nào cũng có chỗ ngồi quen chân.
|
| Vạch sau xúm lại thật gần
| Thì về một chỗ, chẳng cần hỏi ai.
| Nước nào thức suốt đêm dài
| Cũng quen hai mức, một hai rõ ràng.
|
| Tắt đèn đi ngủ nhẹ nhàng,
| Chuông còn điểm mãi, chẳng màng ngồi nghe.
:::

## Cánh cửa tiếp theo

Cô bé Alice cầm dải giấy và nhìn các dấu của mình: $14$; $11$; $10{,}25$; $10{,}0625$. Cô không ghi dấu đang ở đâu. Cô ghi mỗi lần nó đã dời đi bao xa. Đầu tiên là $3$ xentimét, rồi $0{,}75$, rồi $0{,}1875$, lần sau luôn bằng một phần tư lần trước. Cuối cùng dấu nằm ở $10$. Vậy tất cả các lần dời cộng lại phải dài bằng quãng đường từ $14$ đến $10$:

$$3+\frac34+\frac3{16}+\frac3{64}+\cdots=4.$$

![Hình 3. Các lần dời của dấu, đặt nối đuôi nhau. Chúng lấp đầy bốn xentimét.](figs/04-vi.svg)

Cô đưa cho Oliver xem. Ở đó có vô hạn con số, không số nào bằng không, mà tổng lại là $4$. Cậu bảo thế là ăn gian, vì có ai cộng hết được đâu. Rồi hai bạn cùng nhớ đến các âu nước. Âu nào thì mực nước cũng là một tổng như vậy từ đầu đến giờ. Sau mỗi hồi chuông có thêm một phần, và vạch trên tường là tổng tính đến lúc ấy.

Cho đến giờ, hai bạn toàn nhìn vào các vạch. Nhưng nhiều khi ta chỉ có danh sách các phần, giống như một tờ hóa đơn chưa ghi tổng cộng. Ở âu thứ nhất, các phần rất nhỏ, và nước dừng lại. Ở âu thứ chín, các phần cũng rất nhỏ, mà nước vượt mọi bức tường. Vô hạn bước nhỏ cộng lại thì được bao nhiêu, và chỉ nhìn vào các bước có biết được không?
