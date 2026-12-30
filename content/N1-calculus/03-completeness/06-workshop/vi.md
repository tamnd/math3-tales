---
title: Căn bếp trên âu thứ mười một
form: 2
quote: "Cứ rung chuông thoải mái. Đã ngủ được trên âu thứ mười một thì còn gì mà không ngủ nổi."
by: "Ông Kolumm, nói vọng qua cửa phòng ngủ"
---

Ông Kolumm đang ngủ. Trên bàn bếp có ba cái trong bộ nĩa đồng, cái chuông, một cỗ bài và một dải giấy ông cắt ra từ tờ khai cũ. Miếng pho mát nằm trên kệ, khô ráo. Ai ghé vào cũng được thử, chỉ xin nhớ để cái chuông lại chỗ cũ.

## Phòng thí nghiệm

### 1. Cái nĩa của người giữ âu

Cái nĩa chỉ hỏi một điều: hai vạch có gần nhau hơn khoảng cách giữa hai răng nĩa không? Người rung chuông là bạn. *Hãy tìm hồi chuông sớm nhất mà từ đó trở đi, nĩa vừa với hai vạch bất kỳ*, tính cả vạch của chính hồi ấy. Có ba âu để thử. Ở âu thứ nhất, hồi chuông $n$ thêm vào $\frac1{n^2}$ mét. Ở âu thứ tám, hồi lẻ thêm $\frac1n$ mét, hồi chẵn bớt $\frac1n$ mét. Ở âu thứ chín, lần nào cũng thêm $\frac1n$.

Hãy đoán trước: với nĩa một xentimét, âu nào phải chờ lâu nhất?

::: {.play #keepers-fork}
![](figs/01-vi.svg)

**Từ hồi chuông nào thì nĩa vừa?** Chọn một âu và một cái nĩa, rồi kéo thanh trượt để chọn hồi chuông. Răng dưới của nĩa luôn đặt ở vạch thấp nhất từ hồi ấy trở đi. Tranh vẽ âu thứ nhất, từ hồi 5 và từ hồi 10. Vạch màu cam là vạch không lọt vào nĩa.

Không có màn hình thì làm trên giấy: lấy máy tính bỏ túi, viết các vạch của âu thứ tám thành một cột: $1$; $0{,}5$; $0{,}833$; $0{,}583$ và tiếp nữa. Cắt một khe dài $10$ xentimét trên miếng bìa, vẽ bức tường đúng cỡ thật lên cuộn giấy dán tường, rồi áp miếng bìa vào các vạch về sau.
:::

Đây là kết quả. Đoán xong hãy đọc.

| Âu | Nĩa 50 cm | Nĩa 10 cm | Nĩa 1 cm |
|---|---:|---:|---:|
| Âu thứ nhất | hồi 2 | hồi 10 | hồi 100 |
| Âu thứ tám | hồi 2 | hồi 10 | hồi 100 |
| Âu thứ chín | không bao giờ | không bao giờ | không bao giờ |

Hai hàng đầu giống hệt nhau, dù nước ở âu thứ nhất nhích dần lên còn nước ở âu thứ tám thì lên xuống. Đó không phải là tình cờ. Ở âu thứ tám, từ hồi $n$ trở đi cặp xa nhau nhất là vạch $n$ và vạch liền sau, cách nhau $\frac1{n+1}$ mét. Với $n=9$ đó là đúng mười xentimét, mà vừa khít thì không tính là lọt. Với $n=10$ thì đã nhỏ hơn.

Ở âu thứ nhất, ta xét toàn bộ phần nước còn thêm vào sau hồi $n$. Phần nước của hồi $k$ nằm giữa hai hiệu:

$$\frac1k-\frac1{k+1}=\frac1{k(k+1)}<\frac1{k^2}<\frac1{(k-1)k}=\frac1{k-1}-\frac1k.$$

Cộng tất cả lại, bắt đầu từ $k=n+1$. Mọi thứ ở giữa triệt tiêu. Bên trái còn $\frac1{n+1}$, bên phải còn $\frac1n$. Vì thế sau hồi $9$ nước còn thêm hơn $\frac1{10}$ mét, sau hồi $10$ thì chưa tới $\frac1{10}$ mét.

Ở âu thứ chín, thanh trượt đã hết mà nĩa vẫn chưa vừa. Làm trên giấy thì hết giấy. Từ hồi $n$ đến hồi $2n$ có $n$ phần nước, mỗi phần ít nhất là $\frac1{2n}$, nên vạch $n$ và vạch $2n$ cách nhau ít nhất nửa mét, dù $n$ lớn đến đâu. Không thanh trượt nào cho thấy điều đó với mọi hồi chuông. Chứng minh thì được.

### 2. Mười lá bài xếp hàng

Lấy các lá bài từ át đến mười, át tính là $1$. Xào lên rồi xếp thành một hàng. Bây giờ hãy tìm bốn lá *tăng dần* từ trái sang phải, hoặc bốn lá *giảm dần*. Bốn lá ấy không cần nằm sát nhau. Cứ xào lại bao nhiêu lần tùy thích. Bạn có xếp được mười lá sao cho không có bốn lá nào tăng dần, cũng không có bốn lá nào giảm dần không?

![Hình 1. Các lá xanh 1, 2, 6, 8 tăng dần. Dưới mỗi lá ghi độ dài của dãy con tăng và dãy con giảm dài nhất kết thúc ở đó.](figs/02-vi.svg)

Không xếp được đâu, và hai con số nhỏ dưới mỗi lá cho biết lý do. Số thứ nhất là độ dài lớn nhất của một dãy con tăng kết thúc ở lá này, số thứ hai cũng như thế với dãy con giảm. *Hai lá khác nhau không bao giờ có cùng một cặp số.* Nếu lá đứng sau lớn hơn, ta nối được lá ấy vào mọi dãy con tăng kết thúc ở lá đứng trước, nên số thứ nhất của lá sau lớn hơn. Nếu lá đứng sau nhỏ hơn thì số thứ hai của lá sau lớn hơn. Giả sử không có dãy con tăng hay giảm nào dài quá ba lá. Khi đó chỉ dùng được các số $1$, $2$ và $3$, tức là có $3\cdot3=9$ cặp. Mười lá bài thì cần mười cặp.

Với chín lá thì còn thoát được: $3,2,1,6,5,4,9,8,7$. Với con hải âu ta đã gặp chuyện này, trên một danh sách vô tận. Ở đó thì không thoát được: nhờ các chỗ canh, lúc nào cũng có một dãy con chỉ tăng hoặc chỉ giảm. Mười lá bài là một mẩu nhỏ của định lý ấy, vừa đủ để cầm trong tay.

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

Sau ba lượt, sai số chưa tới một milimét, mà chẳng ai phải đo đạc gì. Lần gấp đầu cho nếp gấp ở chính giữa dấu $m$ và $30$, tức là ở $\frac{m+30}2$. Lần gấp sau chia đôi quãng từ $0$ đến nếp gấp, nên dấu mới ở $\frac{m+30}4$. Chỗ ấy cách $10$ bao xa?

$$\frac{m+30}4-10=\frac{m-10}4.$$

Mỗi lượt gấp chỉ còn lại một phần tư sai số. Các dấu giảm dần và luôn ở trên $10$. Vì thế chúng có giới hạn $L$, theo định lý của âu thứ nhất. Và cũng như với cạnh của tấm vải vuông, giới hạn phải tuân theo chính quy tắc ấy: $L=\frac{L+30}4$, từ đó $L=10$. Hãy làm lại, lần này đoán $5$. Bây giờ các dấu đi thế nào? Câu trả lời nằm ở đầu phần lời giải.

## Câu đố

Mấy câu đầu dễ. Đến hai câu cuối thì nên pha một tách trà.

1. Một âu được thêm $\frac12$, $\frac14$, $\frac18$ mét và cứ thế tiếp tục. Sau hồi $n$ còn thiếu bao nhiêu thì đầy một mét? Từ hồi nào thì nĩa một xentimét vừa?
2. Với mỗi trường hợp, hãy nêu một danh sách, hoặc cho biết vì sao không có. (a) Bị chặn nhưng không có giới hạn. (b) Có giới hạn nhưng không tăng cũng không giảm. (c) Tăng và bị chặn nhưng không có giới hạn.
3. $\left(1+\frac1n\right)^{n+5}$ và $\left(1+\frac1{2n}\right)^{2n}$ tiến đến đâu? Không cần máy tính.
4. Một danh sách có các vạch ở $\sqrt n$. Chứng minh rằng các bước rồi sẽ nhỏ hơn mọi cái nĩa. Danh sách có hội tụ không?
5. Trong một danh sách, các hồi chẵn tiến đến số $A$, các hồi lẻ tiến đến số $B$, và các hồi $3,6,9,\dots$ cũng tiến đến một số nào đó. Chứng minh rằng cả danh sách hội tụ.
6. Tìm một danh sách sao cho *mọi* số từ $0$ đến $1$ đều là chỗ mà một dãy con nào đó tiến đến. Giới hạn trên và giới hạn dưới của danh sách ấy là bao nhiêu?
7. Hai âu nước không yên cùng chảy vào một bể, và các vạch của chúng được cộng lại. Chứng minh rằng giới hạn trên của tổng không vượt quá tổng của hai giới hạn trên. Tìm một ví dụ mà giới hạn trên của tổng nhỏ hơn hẳn.
8. Một danh sách bắt đầu bằng $1$, và số tiếp theo luôn là $1+\frac1{\text{số vừa rồi}}$. Ta được $1,2,\frac32,\frac53,\frac85$. Danh sách nhảy lên nhảy xuống. Chứng minh rằng mỗi bước dài nhiều nhất bằng nửa bước trước. Danh sách tiến đến đâu?

*Gợi ý.* Câu 5: hồi chuông nào thuộc cùng lúc hai trong ba dãy con? Câu 6: đi từ $0$ đến $1$ hết lượt này đến lượt khác, mỗi lượt bước nhỏ hơn. Câu 7: lấy một độ rộng $\varepsilon$ và dùng dòng đầu của giới hạn trên cho từng âu. Câu 8: nếu $b=1+\frac1a$ thì tích $ab$ lớn bao nhiêu?

::: {.answers}
**Lời giải.** Dải giấy khi đoán $5$: các nếp gấp ở $17{,}5$; $19{,}375$; $19{,}84375$, các dấu ở $8{,}75$; $9{,}6875$; $9{,}921875$. Lần này các dấu tăng dần và luôn ở dưới $10$. Sai số là $5$, rồi $1{,}25$, rồi $0{,}3125$, lượt nào cũng chỉ còn một phần tư.

1. Còn thiếu $\frac1{2^n}$. Nĩa vừa từ hồi $7$, vì từ đó hai vạch bất kỳ cách nhau chưa tới $\frac1{128}$ mét. Ở hồi $6$ con số là $\frac1{64}$, khoảng $1{,}6$ xentimét, vẫn quá nhiều.
2. (a) Âu thứ mười một, hoặc đơn giản là $1,-1,1,-1$ và cứ thế. (b) Âu thứ tám. (c) Không có. Đó chính là định lý của âu thứ nhất.
3. Cả hai tiến đến $e$. Biểu thức đầu là $\left(1+\frac1n\right)^n$ nhân với năm thừa số đều tiến đến $1$. Biểu thức sau gồm các số ở vị trí chẵn trong danh sách của âu thứ hai. Đó là một dãy con, mà cả dãy tiến đến đâu thì dãy con cũng tiến đến đó.
4. Ta có $\sqrt{n+1}-\sqrt n=\frac1{\sqrt{n+1}+\sqrt n}$, và số này tiến đến $0$. Nhưng vạch $n$ và vạch $4n$ cách nhau $\sqrt n$, nên không cái nĩa nào vừa. Danh sách vượt mọi độ cao.
5. Gọi $C$ là số mà các hồi $3,6,9,\dots$ tiến đến. Các hồi $6,12,18,\dots$ là một dãy con của chúng, nên tiến đến $C$. Nhưng đó cũng là các hồi chẵn, nên tiến đến $A$. Do đó $A=C$. Tương tự, các hồi $3,9,15,\dots$ là hồi lẻ, nên $B=C$. Các hồi chẵn và các hồi lẻ tiến đến cùng một số. Với mỗi $\varepsilon$, từ một hồi nào đó các vạch chẵn cách số ấy chưa tới $\varepsilon$, và từ một hồi khác các vạch lẻ cũng vậy. Kể từ hồi muộn hơn trong hai hồi ấy, điều này đúng với mọi vạch.
6. Đi từ $0$ đến $1$ bằng các bước $\frac12$, rồi bằng các bước $\frac13$, rồi $\frac14$ và cứ thế: $0,\frac12,1,0,\frac13,\frac23,1,0,\frac14$. Lấy một số $x$ bất kỳ từ $0$ đến $1$. Trong lượt đi bằng các bước $\frac1k$ có một vạch cách $x$ nhiều nhất $\frac1k$. Ở mỗi lượt ta chọn một vạch như thế. Các vạch ấy là một dãy con tiến đến $x$. Giới hạn trên là $1$, giới hạn dưới là $0$.
7. Gọi $A$ và $B$ là hai giới hạn trên. Từ một hồi nào đó, các vạch nằm dưới $A+\varepsilon$ và $B+\varepsilon$, nên tổng nằm dưới $A+B+2\varepsilon$. Do đó giới hạn trên của tổng không vượt quá $A+B+2\varepsilon$. Điều này đúng với mọi $\varepsilon$, dù nhỏ đến đâu, nên giới hạn ấy không vượt quá $A+B$. Với $1,-1,1,-1$ và $-1,1,-1,1$ thì tổng luôn bằng $0$, còn $A+B=2$.
8. Mọi số đều ít nhất bằng $1$. Nếu sau $a$ là $b=1+\frac1a$ thì $ab=a+1\ge2$. Bước kế tiếp dài $\left|\frac1b-\frac1a\right|=\frac{|a-b|}{ab}$, nhiều nhất bằng nửa $|a-b|$. Các bước dài nhiều nhất $1,\frac12,\frac14,\frac18$ và tiếp nữa. Khi đó tất cả các bước còn lại cộng vào nhiều nhất bằng hai lần bước kế tiếp, mà số này tiến đến $0$. Vì thế hai vạch bất kỳ về sau đều gần nhau. Đây là dãy Cauchy, có giới hạn $L$, và từ $L=1+\frac1L$ ta được $L=\frac{1+\sqrt5}2$, khoảng $1{,}618$.
:::

## Sổ tay của cả chương

| Câu hỏi | Trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Nước chỉ dâng thì có dừng không? | Có, nếu bị chặn. Giới hạn là cận trên đúng | Không có tường thì nước vượt mọi độ cao |
| $e$ là gì? | Giới hạn của $\left(1+\frac1n\right)^n$, khoảng $2{,}718$ | Hệ số nhân tiến đến $1$, nhưng số mũ cũng lớn lên |
| Dãy nhảy lung tung mà không rời bức tường. Còn lại gì? | Một dãy con hội tụ (Bolzano và Weierstrass) | Có thể có nhiều chỗ như thế |
| Chưa biết giới hạn thì làm sao thấy là có? | Hai vạch bất kỳ về sau đều gần nhau (Cauchy) | Xét mọi cặp vạch về sau, đừng chỉ xét hai vạch liền nhau |
| Dãy không bao giờ yên. Nói được gì? | $\limsup$ và $\liminf$, thói quen cao nhất và thấp nhất | Thói quen không phải là kỷ lục |
| Khi nào thì rốt cuộc dãy vẫn yên? | Khi hai số ấy là một | |

Mọi câu trả lời ấy đều dựa vào một điều. Trục số thực không có kẽ hở: mỗi tập hợp không rỗng và bị chặn đều có cận trên đúng. Trên một bức tường chỉ toàn phân số thì năm câu trả lời đầu không còn đúng. Nước dâng có thể dừng ở $\sqrt2$, mà số ấy không có trên tường. Số $e$ cũng không có ở đó. Con hải âu có thể quay về gần một chỗ thiếu như thế, các vạch về sau có thể xúm lại quanh đó, và thói quen cao nhất cũng có thể không có.

::: {.verse}
**Khi ông giữ âu ngủ**

| Nước dâng mà chẳng tràn bờ
| Thì rồi cũng đứng, ta chờ mà thôi.
| Hải âu chẳng bỏ tường vôi,
| Thế nào cũng có chỗ ngồi quen chân.
|
| Vạch sau xúm lại thật gần
| Thì về một chỗ, chẳng cần hỏi ai.
| Nước nào thức suốt đêm dài
| Cũng quen hai mức, chẳng sai, rõ ràng.
|
| Tắt đèn đi ngủ nhẹ nhàng,
| Chuông còn điểm mãi, chẳng màng ngồi nghe.
:::

## Cánh cửa tiếp theo

Cô bé Alice cầm dải giấy và nhìn các dấu của mình: $14$; $11$; $10{,}25$; $10{,}0625$. Bên cạnh, cô ghi mỗi lần dấu đã dời đi bao xa. Đầu tiên là $3$ xentimét, rồi $0{,}75$, rồi $0{,}1875$, lần sau luôn bằng một phần tư lần trước. Cuối cùng dấu nằm ở $10$. Do đó tất cả các lần dời cộng lại phải dài bằng quãng đường từ $14$ đến $10$:

$$3+\frac34+\frac3{16}+\frac3{64}+\cdots=4.$$

![Hình 3. Các lần dời của dấu, đặt nối đuôi nhau. Chúng lấp đầy bốn xentimét. Các khúc sau khúc thứ ba quá nhỏ nên không ghi số.](figs/04-vi.svg)

Cô đưa cho Oliver xem. Ở đó có vô hạn con số, không số nào bằng không, mà tổng lại là $4$. Cậu bảo thế là ăn gian, vì có ai cộng hết được đâu. Rồi hai bạn cùng nhớ đến âu thứ nhất, âu thứ tám và âu thứ chín. Thì ra lâu nay mực nước ở đó cũng là một tổng như thế. Mỗi hồi chuông thêm vào hay bớt đi một phần, và vạch trên tường là tổng tính đến lúc ấy.

Cho đến giờ, hai bạn toàn nhìn vào các vạch. Nhưng nhiều khi ta chỉ có danh sách các phần, giống như một tờ hóa đơn chưa ghi tổng cộng. Ở âu thứ nhất, các phần rất nhỏ, và nước dừng lại. Ở âu thứ chín, các phần cũng rất nhỏ, mà nước vượt mọi bức tường. Vô hạn bước nhỏ cộng lại thì được bao nhiêu, và chỉ nhìn vào các bước có biết được không?
