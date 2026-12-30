---
title: Người đưa thư muốn đi mọi ngả
form: 2
quote: "Bác Thomas ơi, có bao nhiêu lối cũng được ạ. Chỉ xin một lối đến nơi trước bữa tối."
by: "Người trên lâu đài, nhắn bác đưa thư"
---

Hôm thứ hai, bác đưa thư Thomas lên lâu đài theo lối rừng. Hôm thứ ba, bác đi lối cầu. Đến trưa thứ tư, cô bé Alice và cậu bé Oliver thấy bác vẫn còn ở quảng trường làng, tay cầm mấy lá thư của lâu đài, đứng yên một chỗ. Bác đã tự hứa mỗi ngày phải đi một lối mới, mà cả hai lối đều đi rồi. Trên lâu đài, người ta bắt đầu ngó ra cửa sổ.

Bác lật một chiếc phong bì, vẽ bản đồ cho hai bạn xem. Có bốn nơi và năm đoạn đường. Từ quảng trường có thể đi thẳng vào rừng hoặc đi thẳng đến cầu, từ mỗi nơi ấy lại có đường lên thẳng lâu đài, và giữa rừng với cầu cũng có một đoạn đường. "Sao cứ phải đi hai đoạn nhỉ?" bác nói. "Đi ba đoạn cũng được chứ. Mười đoạn cũng được." Nếu đi ba đoạn đường thì có mấy cách lên lâu đài? Bốn đoạn thì sao, mười đoạn thì sao? Có biết được mà không cần đi hết không?

![Hình 1. Bản đồ của bác Thomas. A là quảng trường, B là rừng, C là cầu, D là lâu đài.](figs/01-vi.svg)

## Tấm bản đồ không có hình

Oliver muốn vẽ ngay. Alice thì chép bản đồ thành một cái bảng trước đã. Cô viết tên các nơi ở bên cạnh và ở trên đầu. Có đoạn đường đi thẳng từ nơi này đến nơi kia thì cô ghi 1, không có thì cô ghi 0.

| Từ \ đến | A, quảng trường | B, rừng | C, cầu | D, lâu đài |
|---|---:|---:|---:|---:|
| A, quảng trường | 0 | 1 | 1 | 0 |
| B, rừng | 1 | 0 | 1 | 1 |
| C, cầu | 1 | 1 | 0 | 1 |
| D, lâu đài | 0 | 1 | 1 | 0 |

Một mạng gồm những nơi chốn và những đoạn đường nối chúng như thế gọi là một **đồ thị**, còn cái bảng là **ma trận kề** của đồ thị. "Kề" là ở ngay cạnh nhau. Ta gọi ma trận này là $M$. Hàng đầu cho biết đứng ở quảng trường thì thấy gì: một đoạn đường vào rừng, một đoạn đường ra cầu, ngoài ra không còn gì. Cộng một hàng lại, ta được số đoạn đường bắt đầu từ nơi ấy. Đường nào cũng đi được cả hai chiều, nên hai bên đường chéo chính của bảng giống nhau như soi gương. Ta nói $M$ là ma trận đối xứng.

Bây giờ không có chiếc phong bì cũng được, vì mọi thứ cần dùng đã nằm trong bảng. Bảng không nói rừng tối hay cầu dài. Bảng chỉ nói nơi nào nối với nơi nào.

## Bác Thomas để quên một lá thư

Hôm thứ năm, bác Thomas đi ba đoạn đường: rừng, cầu, lâu đài. Hôm thứ sáu, bác đi cầu, rừng, lâu đài. Đến thứ bảy thì có chuyện. Vừa tới rừng, bác nhớ ra còn một lá thư bỏ quên trên thành giếng ở quảng trường. Bác quay về lấy, vào rừng lần nữa, rồi mới lên lâu đài. Bác thích lắm. Thế là bốn đoạn đường, mà lối này bác chưa đi bao giờ.

Oliver bảo như vậy đâu phải lối mới, vì bác vào rừng những hai lần. Thế thì có tính hay không? Còn tùy ta muốn đếm cái gì, nên ở đây cần hai từ khác nhau. Một **hành trình** là một dãy đoạn đường nối tiếp nhau, đoạn đường sau bắt đầu ở nơi đoạn đường trước kết thúc. Hành trình được phép trở lại nơi cũ và đi lại đoạn đường cũ. Hôm thứ bảy, bác Thomas đi hành trình A, B, A, B, D. Một **đường đi sơ cấp** thì không được qua nơi nào hai lần. Từ A đến D chỉ có bốn đường đi sơ cấp, đúng bốn lối bác đã đi từ thứ hai đến thứ sáu. (Nhiều sách giáo khoa gọi hành trình là *đường đi*.) Trong truyện này ta đếm các hành trình. Số đoạn đường trong một hành trình gọi là **độ dài** của hành trình ấy. Con đường nào đi hai lần thì tính hai.

![Hình 2. Bên trái là đường đi sơ cấp A, B, C, D. Bên phải là hành trình hôm thứ bảy, A, B, A, B, D. Bác đi đoạn đường giữa A và B ba lần.](figs/02-vi.svg)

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
| Quay lui, chẳng dám dừng.
|
| Ngồi thở, xoa đầu gối,
| Bác bỗng dưng cười vang:
| "Quay về mà cũng tính,
| Thì lối còn thênh thang!"
:::

## Oliver hết giấy

Có mấy hành trình độ dài bốn lên lâu đài? Oliver định viết ra cho hết. Cậu bắt đầu từ A, B, A, B, D, tìm được tám, rồi chín, rồi một cái nữa, hóa ra lại là cái thứ ba đã viết. Cậu đã viết kín chiếc phong bì, mặt sau một tờ hóa đơn và cả ống tay áo bên trái, mà vẫn chưa dám đặt bút xuống. Liệt kê thì khổ ở chỗ ấy. Tìm mãi chẳng ra thêm, đâu có nghĩa là đã hết.

Giáo sư Abel nãy giờ ngồi trên thành giếng. Ông bảo chỉ cần nhìn vào đoạn đường cuối cùng. Muốn lên lâu đài thì phải từ rừng hoặc từ cầu đi lên. Vậy ai đến lâu đài sau ba đoạn thì sau hai đoạn phải đang ở trong rừng hoặc trên cầu. Đi hai đoạn thì chỉ có một cách vào rừng là A, C, B, và một cách ra cầu là A, B, C. Mỗi hành trình ấy đi tiếp lên lâu đài theo đúng một cách, ngoài ra không còn hành trình nào khác. Vậy có $1+1=2$ hành trình độ dài ba. Bác Thomas biết cả hai: đó là lối bác đi hôm thứ sáu và lối bác đi hôm thứ năm.

## Trước đó một đoạn đường, bác đứng ở đâu

Bây giờ ta hỏi như thế cho cả bốn nơi, chứ không riêng rừng và cầu. Sau hai đoạn đường, bác Thomas cũng có thể đã quay về quảng trường, theo hai cách, hoặc đã ở lâu đài, cũng theo hai cách. Viết theo thứ tự A, B, C, D, số hành trình độ dài hai làm thành hàng $(2,1,1,2)$. Còn từ đâu có đường lên lâu đài? Cột cuối của $M$ cho biết điều đó: $(0,1,1,0)$. Ta nhân hai số của cùng một nơi với nhau, rồi cộng lại:

$$2\cdot0+1\cdot1+1\cdot1+2\cdot0=2$$

Nơi nào không có đường thì số 0 chặn lại, nơi nào có đường thì số 1 cho đi qua. Mà đây chính là hàng nhân cột, như ở truyện 3.2. Bản thân hàng $(2,1,1,2)$ cũng tính ra được y như vậy, từ hàng đầu của $M$ và bốn cột của $M$. Cách tính đúng cho quảng trường thì cũng đúng cho ba nơi còn lại. Vì thế ta mới đem cái bảng nhân với chính cái bảng ấy.

Oliver không tin lắm. Ở hàng A, cột D là số 0, cậu nói, nhân kiểu gì thì 0 vẫn là 0. Nhưng nhân hai ma trận không phải là nhân từng ô với nhau. Ta đi dọc một hàng của ma trận thứ nhất và một cột của ma trận thứ hai:

$$M^2=\begin{pmatrix}2&1&1&2\\1&3&2&1\\1&2&3&1\\2&1&1&2\end{pmatrix}\qquad M^3=\begin{pmatrix}2&5&5&2\\5&4&5&5\\5&5&4&5\\2&5&5&2\end{pmatrix}$$

Ở hàng A, cột D của $M^2$, ta được $0\cdot0+1\cdot1+1\cdot1+0\cdot0=2$. Thế là từ chỗ có số 0 vẫn ra được một số khác 0, và đó chính là hai lối bác Thomas đi hôm thứ hai và hôm thứ ba. Cũng chỗ ấy trong $M^3$ lại là số 2, tức là hai lối bác đi hôm thứ năm và hôm thứ sáu.

Mỗi lần nhân thêm là thêm một đoạn đường, với mọi cặp nơi chốn. $M$ đếm các hành trình độ dài một, $M^2=M\cdot M$ đếm các hành trình độ dài hai, $M^3=M^2\cdot M$ đếm các hành trình độ dài ba, và cứ thế mãi. **Phần tử ở hàng $i$, cột $j$ của $M^k$ là số hành trình độ dài $k$ từ nơi $i$ đến nơi $j$.**

![Hình 3. Trước lâu đài một đoạn đường: có 5 hành trình độ dài ba đến rừng và 5 đến cầu, mỗi mũi tên nét đứt thay cho cả năm. Vậy có 10 hành trình độ dài bốn đến lâu đài.](figs/03-vi.svg)

Với bác Thomas, ta chỉ cần hàng đầu, và muốn tính tiếp bao lâu cũng được. Dưới chữ B, ta luôn viết tổng các số ở A, C và D của hàng trên. Dưới chữ D, ta viết tổng của B và C.

| Độ dài | đến A | đến B | đến C | đến D, lâu đài |
|---|---:|---:|---:|---:|
| 1 | 0 | 1 | 1 | 0 |
| 2 | 2 | 1 | 1 | 2 |
| 3 | 2 | 5 | 5 | 2 |
| 4 | 10 | 9 | 9 | 10 |
| 5 | 18 | 29 | 29 | 18 |

Ai tính tiếp đến hàng thứ mười thì thấy dưới chữ D là 2330. Bác Thomas nhìn xuống đôi ủng của mình và bảo trước mắt đi ba, bốn đoạn là được rồi.

Oliver đi tìm hành trình thứ mười và tìm ra, vì bây giờ cậu biết chắc là có. Đó là A, C, D, C, D: đến lâu đài một lần, quay xuống cầu rồi mới lên lại. Bác Thomas bảo hôm nào đi lối ấy thì lâu đài nhận thư muộn hơn một chút.

![Hình 4. Số hành trình từ quảng trường đến lâu đài với từng độ dài.](figs/04-vi.svg)

## Các bảng ấy còn biết gì nữa

Trên đường chéo chính của $M^2$ là các số 2, 3, 3, 2. Chúng đếm những hành trình độ dài hai từ một nơi về lại chính nơi ấy. Muốn thế chỉ có một kiểu: đi ra theo một đoạn đường rồi về cũng theo đoạn đường đó. Vậy đây là số đoạn đường ở mỗi nơi.

Trên đường chéo chính của $M^3$ là các số 2, 4, 4, 2. Muốn sau ba đoạn đường lại về đến nhà thì phải đi vòng quanh một tam giác. Từ quảng trường có hai vòng như thế, A, B, C, A và A, C, B, A, thật ra là một tam giác đi theo hai chiều. Mỗi tam giác lại có thể bắt đầu từ đỉnh nào trong ba đỉnh cũng được, nên cả thảy được đếm $3\cdot2=6$ lần. Tổng các số trên đường chéo chính là $2+4+4+2=12$, mà một phần sáu của 12 là 2. Trên bản đồ có hai tam giác.

![Hình 5. Hai tam giác A, B, C và B, C, D. Số màu xanh cho biết từ mỗi nơi có mấy hành trình trở về sau ba đoạn đường.](figs/05-vi.svg)

Các bảng ấy cũng biết hai nơi khác nhau cách nhau bao xa. **Khoảng cách** ở đây là số đoạn đường ít nhất cần đi từ nơi này đến nơi kia. Ta lần lượt lấy các bảng $M$, $M^2$, $M^3$ và nhìn vào cùng một ô. Ở hàng A, cột D, $M$ có số 0 còn $M^2$ có số 2, nên lâu đài ở khoảng cách 2. Bảng đầu tiên mà ở ô ấy không còn là số 0 cho ta khoảng cách. Với bốn nơi thì chỉ cần xem đến $M^3$, vì lối ngắn nhất chẳng qua nơi nào hai lần, nên có nhiều nhất ba đoạn. Nếu đến đó ô ấy vẫn là số 0 thì từ nơi này không có lối nào đến nơi kia.

Nhưng phải cẩn thận với số 0. Bác Thomas có một người em gái sống ở một xóm chỉ có hai nhà, giữa hai nhà có một đoạn đường. Đi một đoạn thì sang nhà bên kia, đi hai đoạn thì về lại nhà mình, đi ba đoạn thì lại ở bên kia. Vì vậy, với nhà bên kia, các bảng cho 1, 0, 1, 0, 1, 0, cứ thế mãi. Số 0 trong $M^k$ chỉ nói rằng không có hành trình nào gồm *đúng* $k$ đoạn đường. Như thế chưa phải là không đến được.

## Đường trượt và những mạng lớn hơn

Mùa đông, trẻ con trên lâu đài ngồi lên khay trà trượt một mạch từ lâu đài xuống quảng trường. Theo lối ấy thì không ai trèo lên được. Alice ghi đoạn đường này vào bảng: thêm số 1 ở hàng D, cột A, còn ở hàng A, cột D vẫn là số 0. Bảng không đối xứng nữa. Khi có đường một chiều, phải nhớ rằng hàng là nơi *đi*, cột là nơi *đến*. Cách đếm vẫn đúng, vì ta chỉ hỏi từ đâu có đường đến nơi cuối cùng. Chỉ hai quy tắc về đường chéo chính là cần đường đi được cả hai chiều.

![Hình 6. Đường trượt chỉ đi xuống. Trong bảng, đường ấy là một số 1 chứ không phải hai.](figs/06-vi.svg)

Với bốn nơi thì chẳng cần đến bảng, miễn là có một buổi sáng rảnh và một chiếc phong bì. Nhưng có những mạng không vẽ nổi. Một nước có hàng nghìn nhà ga, còn số trang web nối với nhau thì nhiều đến mức không ai xem hết. Bảng lớn đến thế thì nhìn cũng chẳng thấy gì, nhưng máy tính nhân được.

| Nơi chốn | Đoạn đường nối hai nơi | Một phần tử của $M^2$ cho biết |
|---|---|---|
| Nhà ga | Có tàu chạy thẳng | Có mấy cách đi mà đổi tàu đúng một lần |
| Con người | Hai người quen nhau | Hai người khác nhau có chung bao nhiêu người quen |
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

Đi nhiều nhất năm đoạn đường, bác Thomas đã có $2+2+10+18=32$ lối đi, đủ cho cả tháng, và để dành cho ngày thứ ba mươi hai bác đã mua sẵn đôi ủng mới. Tưởng thế là hết chuyện. Nhưng trên cửa nhà kho gạch đỏ có dán một mẩu giấy, chữ của giáo sư: chiều thứ bảy tới mở cửa, nhớ mang giấy, kéo và một cái bánh quy, cứ làm thử đã rồi hãy hỏi. Với những cỗ máy này, tự tay mình làm thì tìm ra được gì?

## Bí mật toán học

> Một **đồ thị** gồm những nơi chốn (gọi là đỉnh) và những đoạn đường nối chúng (gọi là cạnh). Đánh số các đỉnh từ $1$ đến $n$. **Ma trận kề** $M$ có phần tử $1$ ở hàng $i$, cột $j$ nếu có một đoạn đường đi thẳng từ $i$ đến $j$, và có phần tử $0$ nếu không. Nếu đường nào cũng đi được hai chiều thì $M$ đối xứng.
>
> Một **hành trình** độ dài $k$ là một dãy $k$ đoạn đường nối tiếp nhau, đoạn đường sau bắt đầu ở nơi đoạn đường trước kết thúc. Một **đường đi sơ cấp** là hành trình không qua nơi nào hai lần.
>
> **Đếm hành trình:** với $k=1,2,3,\dots$, phần tử ở hàng $i$, cột $j$ của $M^k$ là số hành trình độ dài $k$ từ $i$ đến $j$. Lý do là tổng
>
> $$(M^{k+1})_{ij}=(M^k)_{i1}M_{1j}+(M^k)_{i2}M_{2j}+\dots+(M^k)_{in}M_{nj}$$
>
> cộng qua mọi nơi mà từ đó đoạn đường cuối cùng có thể đến $j$.
>
> **Nếu đường nào cũng đi được hai chiều và không có đường nào nối một nơi với chính nơi ấy:** đường chéo chính của $M^2$ cho biết số đoạn đường ở mỗi nơi, còn tổng các số trên đường chéo chính của $M^3$ bằng sáu lần số tam giác.

Hai chữ nhỏ viết sau dấu ngoặc là một địa chỉ: $(M^k)_{ij}$ là phần tử ở hàng $i$, cột $j$ của $M^k$. Trên bản đồ của chúng ta, $i$ là quảng trường, số 1, còn $j$ là lâu đài, số 4. Dấu ba chấm thay cho những nơi ở giữa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận kề $M$ | "Từ" ở bên cạnh, "đến" ở trên đầu | Làm việc với mạng không vẽ nổi |
| Hành trình và đường đi sơ cấp | Bác Thomas quay về lấy thư | Biết mình đang đếm cái gì |
| Phần tử của $M^k$ | Hai nơi đứng trước lâu đài một đoạn đường | Đếm mà không phải liệt kê |
| Đường chéo chính của $M^2$ | Ra một đoạn đường, về cũng đoạn đường ấy | Đếm số đoạn đường ở mỗi nơi |
| Đường chéo chính của $M^3$ | Vòng quanh tam giác, ba đoạn đường là về nhà | Đếm số tam giác |
| Bảng đầu tiên mà ô ấy khác 0 | Lâu đài hiện ra trong $M^2$ | Tìm khoảng cách giữa hai nơi khác nhau |
| Không đối xứng | Trượt xuống bằng khay trà | Đường một chiều, liên kết, dòng chảy |

## Thử nghĩ xem

1. Người ta đang sửa cầu ở phía quảng trường, nên đoạn đường giữa A và C bị đóng. Hãy viết bảng mới. Từ quảng trường đến lâu đài có mấy hành trình độ dài hai, mấy hành trình độ dài ba?
2. Hãy tìm số hành trình độ dài năm từ quảng trường đến lâu đài mà không nhân cả ma trận.
3. Có người cộng $M+M^2+M^3$. Phần tử ở hàng A, cột D của tổng này đếm cái gì?

::: {.answers}
**Đáp án.** 1. $\begin{pmatrix}0&1&0&0\\1&0&1&1\\0&1&0&1\\0&1&1&0\end{pmatrix}$. Một hành trình độ dài hai là A, B, D, và một hành trình độ dài ba là A, B, C, D. 2. Trước đó một đoạn đường, bác Thomas ở trong rừng hoặc trên cầu. Với bốn đoạn đường, mỗi nơi ấy có 9 hành trình đến. Vậy có $9+9=18$. 3. Mọi hành trình từ quảng trường đến lâu đài gồm một, hai hoặc ba đoạn đường. Tổng là $0+2+2=4$, đúng bốn lối đi từ thứ hai đến thứ sáu, không kể hôm bác đứng yên một chỗ.
:::

## Ghi chú lịch sử

**Bài toán mang tên người đưa thư.** Vòng đi nào ngắn nhất mà qua mỗi đoạn đường ít nhất một lần rồi trở về nhà? Đó là một câu hỏi khác trên cùng những tấm bản đồ này. Câu hỏi ấy có tên riêng: bài toán người đưa thư Trung Hoa. Năm 1962, trên một tạp chí toán học Trung Quốc, tác giả Kwan Mei-Ko viết về lộ trình tốt nhất cho một người đưa thư. Từ bài báo ấy, Alan Goldman ở Cục Tiêu chuẩn Quốc gia Hoa Kỳ gợi ý cái tên này cho Jack Edmonds, lúc đó cũng làm việc tại đây. Edmonds thấy tên dễ nhớ nên dùng luôn.

*Nguồn: P. E. Black (chủ biên), Dictionary of Algorithms and Data Structures, mục "Chinese postman problem", National Institute of Standards and Technology.*
