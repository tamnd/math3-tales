---
title: Người đưa thư muốn đi mọi ngả
form: 2
---

Thứ hai, bác đưa thư Thomas lên lâu đài theo lối rừng. Thứ ba, bác đi lối cầu. Trưa thứ tư, cô bé Alice và cậu bé Oliver thấy bác vẫn còn ở quảng trường làng, tay cầm mấy lá thư của lâu đài, đứng yên một chỗ. Bác đã tự hứa mỗi ngày phải đi một lối mới, mà cả hai lối đều đi rồi. Trên lâu đài, người ta bắt đầu ngó ra cửa sổ.

Bác lật một chiếc phong bì, vẽ bản đồ cho hai bạn xem. Có bốn nơi và năm con đường. Từ quảng trường có thể đi thẳng vào rừng hoặc đi thẳng đến cầu, từ mỗi nơi ấy lại có đường lên thẳng lâu đài, và giữa rừng với cầu cũng có một con đường. "Sao cứ phải đi hai đường nhỉ?" bác nói. "Đi ba đường cũng được chứ. Mười đường cũng được." Nếu đi ba con đường thì có mấy cách lên lâu đài? Bốn con đường thì sao, mười con đường thì sao? Có biết được mà không cần đi hết không?

![Hình 1. Bản đồ của bác Thomas. A là quảng trường, B là rừng, C là cầu, D là lâu đài.](figs/01-vi.svg)

## Tấm bản đồ không có hình

Oliver muốn vẽ ngay. Alice thì chép bản đồ thành một cái bảng trước đã. Cô viết tên các nơi ở bên cạnh và ở trên đầu. Có con đường đi thẳng từ nơi này đến nơi kia thì cô ghi 1, không có thì cô ghi 0.

| Từ \ đến | A, quảng trường | B, rừng | C, cầu | D, lâu đài |
|---|---:|---:|---:|---:|
| A, quảng trường | 0 | 1 | 1 | 0 |
| B, rừng | 1 | 0 | 1 | 1 |
| C, cầu | 1 | 1 | 0 | 1 |
| D, lâu đài | 0 | 1 | 1 | 0 |

Một mạng gồm những nơi chốn và những con đường nối chúng như thế gọi là một **đồ thị**, còn cái bảng là **ma trận kề** của đồ thị. "Kề" là ở ngay cạnh nhau. Ta gọi ma trận này là $M$. Hàng đầu cho biết đứng ở quảng trường thì thấy gì: một con đường vào rừng, một con đường ra cầu, ngoài ra không còn gì. Cộng một hàng lại, ta được số con đường bắt đầu từ nơi ấy. Đường nào cũng đi được cả hai chiều, nên hai bên đường chéo chính của bảng giống nhau như soi gương. Ta nói $M$ là ma trận đối xứng.

Bây giờ vứt phong bì đi cũng được, vì mọi thứ cần dùng đã nằm trong bảng. Bảng không nói rừng tối hay cầu dài. Bảng chỉ nói nơi nào nối với nơi nào.

## Bác Thomas để quên một lá thư

Thứ năm, bác Thomas đi ba con đường: rừng, cầu, lâu đài. Thứ sáu, bác đi cầu, rừng, lâu đài. Đến thứ bảy thì có chuyện. Vừa tới rừng, bác nhớ ra còn một lá thư bỏ quên trên thành giếng ở quảng trường. Bác quay về lấy, vào rừng lần nữa, rồi mới lên lâu đài. Bác thích lắm. Thế là bốn con đường, mà lối này bác chưa đi bao giờ.

Oliver bảo như vậy không tính, vì bác vào rừng những hai lần. Bác Thomas bảo hai bàn chân bác có tính.

Ở đây cần hai từ khác nhau. Một **hành trình** là một dãy con đường nối tiếp nhau, con đường sau bắt đầu ở nơi con đường trước kết thúc. Hành trình được phép trở lại nơi cũ và đi lại đường cũ. Hôm thứ bảy, bác Thomas đi hành trình A, B, A, B, D. Một **đường đi sơ cấp** thì không được qua nơi nào hai lần. Từ A đến D chỉ có bốn đường đi sơ cấp, đúng bốn lối bác đã đi từ thứ hai đến thứ sáu. (Nhiều sách giáo khoa gọi hành trình là *đường đi*.) Trong truyện này ta đếm các hành trình. Số con đường trong một hành trình gọi là **độ dài** của hành trình ấy. Con đường nào đi hai lần thì tính hai.

![Hình 2. Bên trái là đường đi sơ cấp A, B, C, D. Bên phải là hành trình hôm thứ bảy, A, B, A, B, D. Con đường giữa A và B được đi ba lần.](figs/02-vi.svg)

::: {.verse}
**Một tuần của bác Thomas**

| Thứ hai đi lối rừng,
| Thứ ba đi lối cầu.
| Thứ tư ra đứng ngó:
| Còn lối nào nữa đâu!
|
| Thứ năm rừng rồi cầu,
| Thứ sáu cầu rồi rừng.
| Thứ bảy quên thư, chạy
| Đi về mỏi cả lưng.
|
| Mà lưng càng mỏi rã,
| Bác lại càng cười vang:
| "Quay về mà cũng tính,
| Thì lối còn thênh thang!"
:::

## Oliver hết giấy

Có mười hành trình độ dài bốn. Oliver tìm được tám, rồi chín, rồi lại tìm ra cái thứ ba. Cậu đã viết kín chiếc phong bì, mặt sau một tờ hóa đơn và cả ống tay áo bên trái, mà vẫn không dám nói là đã hết. Vẽ thì khổ ở chỗ ấy. Không ai tìm thêm được cái nào không có nghĩa là không còn cái nào.

Giáo sư Abel nãy giờ ngồi trên thành giếng. Ông đề nghị đem cái bảng nhân với chính nó. Oliver không tin lắm. Ở hàng A, cột D là số 0, cậu nói, nhân kiểu gì thì 0 vẫn là 0. Nhưng nhân hai ma trận không phải là nhân từng ô với nhau. Ta đi dọc một hàng của ma trận thứ nhất và một cột của ma trận thứ hai:

$$M^2=\begin{pmatrix}2&1&1&2\\1&3&2&1\\1&2&3&1\\2&1&1&2\end{pmatrix}\qquad M^3=\begin{pmatrix}2&5&5&2\\5&4&5&5\\5&5&4&5\\2&5&5&2\end{pmatrix}$$

Ở hàng A, cột D của $M^2$, ta được $0\cdot0+1\cdot1+1\cdot1+0\cdot0=2$. Thế là từ chỗ có số 0 vẫn ra được một số khác 0, và đó chính là thứ hai với thứ ba. Cũng chỗ ấy trong $M^3$ lại là số 2, và đó là thứ năm và thứ sáu. Chuyện này có phải tình cờ không?

## Trước đó một đoạn đường, bác đứng ở đâu

Hãy nghĩ đến con đường cuối cùng. Chỉ có thể lên lâu đài từ rừng hoặc từ cầu. Vậy ai đến lâu đài sau ba con đường thì sau hai con đường phải đang ở trong rừng hoặc trên cầu. Ta chỉ cần hỏi có mấy cách đến hai nơi ấy. Trong hàng đầu của $M^2$, ở cột rừng là số 1, ở cột cầu cũng là số 1. Mỗi hành trình ấy đi tiếp lên lâu đài theo đúng một cách, và ngoài ra không còn hành trình nào khác. Vậy có $1+1=2$.

Bây giờ hãy xem phép nhân làm gì. Hàng đầu của $M^2$ là $(2,1,1,2)$, tức là số hành trình độ dài hai từ quảng trường đến A, B, C và D. Cột cuối của $M$ là $(0,1,1,0)$, cho biết từ đâu có đường lên lâu đài:

$$2\cdot0+1\cdot1+1\cdot1+2\cdot0=2$$

Vẫn là câu hỏi lúc nãy. Nơi nào không có đường thì số 0 chặn lại, nơi nào có đường thì số 1 cho đi qua. Hàng nhân cột là cộng lại theo mọi nơi có thể đứng trước đó một đoạn đường.

Cứ như thế ta được số tiếp theo, với mọi cặp nơi chốn. $M$ đếm các hành trình độ dài một, $M^2=M\cdot M$ đếm các hành trình độ dài hai, $M^3=M^2\cdot M$ đếm các hành trình độ dài ba, và cứ thế mãi. **Phần tử ở hàng $i$, cột $j$ của $M^k$ là số hành trình độ dài $k$ từ nơi $i$ đến nơi $j$.**

![Hình 3. Trước lâu đài một đoạn đường: có 5 hành trình độ dài ba đến rừng và 5 đến cầu. Vậy có 10 hành trình độ dài bốn đến lâu đài.](figs/03-vi.svg)

Với bác Thomas, ta chỉ cần hàng đầu, và muốn tính tiếp bao lâu cũng được. Dưới chữ B, ta luôn viết tổng các số ở A, C và D của hàng trên. Dưới chữ D, ta viết tổng của B và C.

| Độ dài | đến A | đến B | đến C | đến D, lâu đài |
|---|---:|---:|---:|---:|
| 1 | 0 | 1 | 1 | 0 |
| 2 | 2 | 1 | 1 | 2 |
| 3 | 2 | 5 | 5 | 2 |
| 4 | 10 | 9 | 9 | 10 |
| 5 | 18 | 29 | 29 | 18 |

Ai tính tiếp đến hàng thứ mười thì thấy dưới chữ D là 2330. Bác Thomas nhìn xuống đôi ủng của mình và bảo trước mắt đi ba, bốn con đường là được rồi.

Oliver đi tìm hành trình thứ mười và tìm ra, vì bây giờ cậu biết chắc là có. Từ quảng trường đi C, D, C, D. Hành trình này qua lâu đài một lần, quay xuống cầu rồi mới lên lại. Bác Thomas bảo hôm nào đi lối ấy thì lâu đài nhận thư muộn hơn một chút.

![Hình 4. Số hành trình từ quảng trường đến lâu đài với từng độ dài.](figs/04-vi.svg)

## Các bảng ấy còn biết gì nữa

Trên đường chéo chính của $M^2$ là các số 2, 3, 3, 2. Chúng đếm những hành trình độ dài hai từ một nơi về lại chính nơi ấy. Muốn thế chỉ có một kiểu: đi ra theo một con đường rồi về cũng theo con đường đó. Vậy đây là số con đường ở mỗi nơi.

Trên đường chéo chính của $M^3$ là các số 2, 4, 4, 2. Muốn sau ba con đường lại về đến nhà thì phải đi vòng quanh một tam giác. Từ quảng trường có hai vòng như thế, A, B, C, A và A, C, B, A, thật ra là một tam giác đi theo hai chiều. Mỗi tam giác lại có thể bắt đầu từ đỉnh nào trong ba đỉnh cũng được, nên cả thảy được đếm $3\cdot2=6$ lần. Tổng các số trên đường chéo chính là $2+4+4+2=12$, mà $12:6=2$. Trên bản đồ có hai tam giác.

![Hình 5. Hai tam giác A, B, C và B, C, D. Số màu xanh cho biết từ mỗi nơi có mấy hành trình trở về sau ba con đường.](figs/05-vi.svg)

Các bảng ấy cũng biết hai nơi cách nhau bao xa. **Khoảng cách** ở đây là số con đường ít nhất cần đi từ nơi này đến nơi kia. Ở hàng A, cột D, $M$ có số 0 còn $M^2$ có số 2, nên lâu đài ở khoảng cách 2. Bảng đầu tiên mà số 0 không còn nữa chính là bảng cho ta khoảng cách.

Nhưng phải cẩn thận với số 0. Bác Thomas có một người em gái sống ở một xóm chỉ có hai nhà, giữa hai nhà có một con đường. Đi một con đường thì sang nhà bên kia, đi hai thì về lại nhà mình, đi ba thì lại ở bên kia. Vì vậy, với nhà bên kia, các bảng cho 1, 0, 1, 0, 1, 0, cứ thế mãi. Số 0 trong $M^k$ chỉ nói rằng không có hành trình nào gồm *đúng* $k$ con đường. Như thế chưa phải là không đến được.

## Đường trượt và những mạng lớn hơn

Mùa đông, trẻ con trên lâu đài ngồi lên khay trà trượt một mạch từ lâu đài xuống quảng trường. Theo lối ấy thì không ai trèo lên được. Alice ghi con đường này vào bảng: thêm số 1 ở hàng D, cột A, còn ở hàng A, cột D vẫn là số 0. Bảng không đối xứng nữa. Khi có đường một chiều, phải nhớ rằng hàng là nơi *đi*, cột là nơi *đến*. Mọi điều khác vẫn đúng, vì ta chỉ hỏi từ đâu có đường đến nơi cuối cùng.

![Hình 6. Đường trượt chỉ đi xuống. Trong bảng, đường ấy là một số 1 chứ không phải hai.](figs/06-vi.svg)

Với bốn nơi thì chẳng cần đến bảng, miễn là có một buổi sáng rảnh và một chiếc phong bì. Nhưng có những mạng không vẽ nổi. Một nước có hàng nghìn nhà ga, còn số trang web nối với nhau thì nhiều đến mức không ai xem hết. Bảng có lớn lên cũng không rối, và máy tính nhân được bảng.

| Nơi chốn | Con đường nối hai nơi | Một phần tử của $M^2$ cho biết |
|---|---|---|
| Nhà ga | Có tàu chạy thẳng | Có mấy cách đi mà đổi tàu đúng một lần |
| Con người | Hai người quen nhau | Hai người có chung bao nhiêu người quen |
| Trang web | Một liên kết | Có mấy cách đến đó sau hai lần bấm |

## Con đường đã đi

![Hình 7. Từ tấm bản đồ đến những cái bảng biết đếm.](figs/07-vi.svg)

Vậy là có thể biết số hành trình mà không cần đi hết. Chỉ cần mỗi lần hỏi: trước đó một đoạn đường, ta có thể đứng ở đâu?

::: {.verse}
**Hỏi rừng, hỏi cầu**

| Ai lên đến cửa lâu đài,
| Đoạn liền trước đó chỉ hai ngả đường.
| Rừng: "Năm lối đến, tỏ tường."
| Cầu thêm năm lối, mười đường chẳng sai.
| Rừng, cầu hỏi lại, lần hai:
| "Lui thêm một đoạn, gặp ai đứng chờ?"
| Hỏi lui cho đến bao giờ
| Gặp mình đứng đó, bên bờ giếng xưa.
:::

Chỉ dùng nhiều nhất năm con đường, bác Thomas đã có $2+2+10+18=32$ lối đi, đủ cho cả tháng, và để dành cho ngày thứ ba mươi hai bác đã mua sẵn đôi ủng mới. Tưởng thế là hết chuyện. Nhưng trên cửa nhà kho gạch đỏ có dán một mẩu giấy, chữ của giáo sư: chiều thứ bảy mở cửa, nhớ mang giấy, kéo và một cái bánh quy, sẽ không có ai giảng giải gì cả. Không ai giảng giải thì với những cỗ máy này, ta tự tìm ra được gì?

## Bí mật toán học

> Một **đồ thị** gồm những nơi chốn (gọi là đỉnh) và những con đường nối chúng (gọi là cạnh). Đánh số các đỉnh từ $1$ đến $n$. **Ma trận kề** $M$ có phần tử $1$ ở hàng $i$, cột $j$ nếu có một con đường đi thẳng từ $i$ đến $j$, và có phần tử $0$ nếu không. Nếu đường nào cũng đi được hai chiều thì $M$ đối xứng.
>
> Một **hành trình** độ dài $k$ là một dãy $k$ con đường nối tiếp nhau, con đường sau bắt đầu ở nơi con đường trước kết thúc. Một **đường đi sơ cấp** là hành trình không qua nơi nào hai lần.
>
> **Đếm hành trình:** với $k=1,2,3,\dots$, phần tử ở hàng $i$, cột $j$ của $M^k$ là số hành trình độ dài $k$ từ $i$ đến $j$. Lý do là tổng
>
> $$(M^{k+1})_{ij}=(M^k)_{i1}M_{1j}+(M^k)_{i2}M_{2j}+\dots+(M^k)_{in}M_{nj}$$
>
> cộng qua mọi nơi mà từ đó con đường cuối cùng có thể đến $j$.
>
> **Nếu đường nào cũng đi được hai chiều và không có đường nào nối một nơi với chính nơi ấy:** đường chéo chính của $M^2$ cho biết số con đường ở mỗi nơi, còn tổng các số trên đường chéo chính của $M^3$ bằng sáu lần số tam giác.

Hai chữ nhỏ viết sau dấu ngoặc là một địa chỉ: $(M^k)_{ij}$ là phần tử ở hàng $i$, cột $j$ của $M^k$. Trên bản đồ của chúng ta, $i$ là quảng trường, số 1, còn $j$ là lâu đài, số 4. Dấu ba chấm thay cho những nơi ở giữa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận kề $M$ | "Từ" ở bên cạnh, "đến" ở trên đầu | Làm việc với mạng không vẽ nổi |
| Hành trình và đường đi sơ cấp | Bác Thomas quay về lấy thư | Biết mình đang đếm cái gì |
| Phần tử của $M^k$ | Hai nơi đứng trước lâu đài một đoạn đường | Đếm mà không phải liệt kê |
| Đường chéo chính của $M^2$ | Ra một con đường, về cũng con đường ấy | Đếm số con đường ở mỗi nơi |
| Đường chéo chính của $M^3$ | Vòng quanh tam giác, ba con đường là về nhà | Đếm số tam giác |
| Bảng đầu tiên hết số 0 | Lâu đài hiện ra trong $M^2$ | Tìm khoảng cách |
| Không đối xứng | Trượt xuống bằng khay trà | Đường một chiều, liên kết, dòng chảy |

## Thử nghĩ xem

1. Người ta đang sửa cầu ở phía quảng trường, nên con đường giữa A và C bị đóng. Hãy viết bảng mới. Từ quảng trường đến lâu đài có mấy hành trình độ dài hai, mấy hành trình độ dài ba?
2. Hãy tìm số hành trình độ dài năm từ quảng trường đến lâu đài mà không nhân cả ma trận.
3. Có người cộng $M+M^2+M^3$. Phần tử ở hàng A, cột D của tổng này đếm cái gì?

::: {.answers}
**Đáp án.** 1. $\begin{pmatrix}0&1&0&0\\1&0&1&1\\0&1&0&1\\0&1&1&0\end{pmatrix}$. Một hành trình độ dài hai là A, B, D, và một hành trình độ dài ba là A, B, C, D. 2. Trước đó một đoạn đường, bác Thomas ở trong rừng hoặc trên cầu. Với bốn con đường, mỗi nơi ấy có 9 hành trình đến. Vậy có $9+9=18$. 3. Mọi hành trình từ quảng trường đến lâu đài gồm một, hai hoặc ba con đường. Tổng là $0+2+2=4$, đúng bốn lối đi từ thứ hai đến thứ sáu, không kể hôm bác đứng yên một chỗ.
:::

## Ghi chú lịch sử

**Bài toán mang tên người đưa thư.** Vòng đi nào ngắn nhất mà qua mỗi con đường ít nhất một lần rồi trở về nhà? Đó là một câu hỏi khác trên cùng những tấm bản đồ này. Câu hỏi ấy có tên riêng: bài toán người đưa thư Trung Hoa. Năm 1962, trên một tạp chí toán học Trung Quốc, tác giả Kwan Mei-Ko viết về lộ trình tốt nhất cho một người đưa thư. Từ bài báo ấy, Alan Goldman ở Cục Tiêu chuẩn Quốc gia Hoa Kỳ gợi ý cái tên này cho Jack Edmonds, lúc đó cũng làm việc tại đây. Edmonds thấy tên dễ nhớ nên dùng luôn. Bác Thomas hẳn sẽ không thích bài toán này. Bác có bao giờ tìm đường ngắn nhất đâu.

*Nguồn: P. E. Black (chủ biên), Dictionary of Algorithms and Data Structures, mục "Chinese postman problem", National Institute of Standards and Technology.*
