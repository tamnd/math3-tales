---
title: Con số trên mỗi viên đá
form: 2
quote: "Xin đừng khắc tên lên bậc thang. Mỗi viên đá đã có sẵn điều để nói."
by: "Tấm biển ở đầu bậc thang bến cảng"
---

Một đêm mùa thu, biển cuốn mất một con số trên bậc thang bến cảng. Sáng hôm sau, Alice và Oliver cùng giáo sư Abel từ Phòng cờ hiệu đi xuống thì thấy viên đá trơ ra, không còn chữ số nào. Trước viên đá là bà trông bậc thang, một bà cụ tay chổi tay đục. Bà không biết phải khắc số mấy.

Bậc thang bến cảng của Thành phố những cây cầu bắt đầu từ phố trên bằng đúng một viên đá. Bậc kế tiếp có hai viên, bậc sau nữa có ba viên, cứ thế rộng dần xuống tới mép nước. Từ viên nào cũng nhảy xuống được hai viên của bậc dưới, một viên bên trái và một viên bên phải. Và trên mỗi viên đá có một con số.

![Hình 1. Sáu bậc đầu tiên của bậc thang bến cảng. Viên đá màu cam bị mất số. Các số 0 nhạt ở hai bên chỉ là tưởng tượng.](figs/01-vi.svg)

Oliver tìm ra quy luật rất nhanh. Trừ viên trên cùng, mỗi số bằng tổng hai số nằm ngay phía trên, chẳng hạn $1+3=4$ và $3+3=6$. Viên ở mép chỉ có một viên phía trên. Ở phía bên kia, ta tưởng tượng thêm một số $0$ thì quy luật vẫn đúng: $0+1=1$. Phía trên viên đá trống là $4$ và $6$. "Mười," cậu nói, và bà cụ đặt mũi đục lên đá.

"Mười cái gì ạ?" Alice hỏi.

Bà cụ lại hạ cái đục xuống. Bà chưa bao giờ khắc một con số mà không biết số ấy đếm cái gì.

## Mười đường xuống

Các nhà toán học gọi bậc thang này là **tam giác Pascal**, và các con số trên đó là **hệ số nhị thức**. Ở chương 7 của tập F1, hai bạn đã gặp phần đầu của tam giác này, xếp bằng mấy phiến đá nhỏ trên một chiếu nghỉ. Tối nào chú mèo Euclid cũng đi xuống qua đó, và mỗi con số đếm các đường đi của chú. "Ở đây cũng thế thôi," bà cụ nói. "Con số cho biết có bao nhiêu đường dẫn xuống viên đá. Đường nào bà cũng quét."

Một **đường xuống** xuất phát từ viên đá trên cùng. Mỗi cú nhảy đưa ta từ một bậc xuống bậc ngay dưới, không bao giờ nhảy lên. Bậc trên cùng được bà cụ gọi là bậc $0$, vì đứng ở đó khi chưa nhảy cú nào. Viên đá trống nằm ở bậc $5$, nên đường nào tới đó cũng gồm năm cú nhảy. Các vị trí trên một bậc thì bà đếm từ trái sang, và cũng đếm từ $0$. Nhờ vậy, vị trí cho biết ta đã nhảy sang phải mấy lần. Viên đá trống ở vị trí $2$.

Vậy một đường xuống viên đá này là một dãy năm cú nhảy, trong đó có hai cú sang phải. Thứ tự thì tùy ý. Dưới đây là tất cả các đường ấy, T là sang trái và P là sang phải.

![Hình 2. Cả mười đường xuống viên đá trống. Hàng trên: cú nhảy cuối sang trái. Hàng dưới: cú nhảy cuối sang phải.](figs/02-vi.svg)

Có mười đường. Nhưng sao phép cộng cũng ra đúng số ấy? Chỉ cần nhìn cú nhảy cuối cùng. Ai tới viên đá trống cũng phải từ một trong hai viên ngay trên nó. Có bốn đường xuống viên mang số $4$, rồi cú nhảy cuối sang phải. Có sáu đường xuống viên mang số $6$, rồi cú nhảy cuối sang trái. Không đường nào thuộc cả hai nhóm, cũng không đường nào bị bỏ sót. Vậy có $4+6=10$ đường, và lý do ấy đúng cho mọi viên đá có hai viên nằm trên.

Oliver thì đếm cách khác. Mỗi cú nhảy có hai hướng, có năm cú nhảy, và $2\cdot2\cdot2\cdot2\cdot2=32$. Phép tính không sai, nhưng trả lời một câu hỏi khác. $32$ đường ấy kết thúc ở đâu đó trên bậc $5$, còn chỉ mười đường kết thúc ở viên đá trống. Cộng mọi viên đá của bậc này lại thì phải được $32$, và quả đúng như vậy:

$$1+5+10+10+5+1=32.$$

Thêm một cú nhảy thì số đường xuống tăng gấp đôi. Thế là biết tổng của cả một bậc mà không cần cộng.

| Bậc | Các viên đá | Tổng |
|---|---|---|
| $0$ | $1$ | $1$ |
| $1$ | $1,\ 1$ | $2$ |
| $2$ | $1,\ 2,\ 1$ | $4$ |
| $3$ | $1,\ 3,\ 3,\ 1$ | $8$ |
| $4$ | $1,\ 4,\ 6,\ 4,\ 1$ | $16$ |
| $5$ | $1,\ 5,\ 10,\ 10,\ 5,\ 1$ | $32$ |

## Hai tay chèo trong năm người

Bà cụ còn có một chiếc thuyền hai chỗ, và trên bến có năm tay chèo đang chờ được đi. Trên mũ của họ có các chữ A, B, C, D và E. Lập được bao nhiêu đội chèo hai người? Trong một đội không có thứ tự: A với B cũng là đội B với A. Alice viết ra hết.

$$\text{AB, AC, AD, AE, BC, BD, BE, CD, CE, DE}$$

Lại mười. Có thể đó là tình cờ, vì hai con số bằng nhau thì chưa phải là lý do. Alice muốn thấy tận mắt mỗi đội chèo là đường xuống nào.

Cô cho năm tay chèo lần lượt trả lời: có đi thuyền không? Có thì nhảy sang phải, không thì nhảy sang trái. Với đội BD, các câu trả lời là không, có, không, có, không. Đó là đường T P T P T, và đường này kết thúc ở viên đá trống, vì có hai cú sang phải.

![Hình 3. Đội BD trở thành một đường xuống. Tay chèo A cho cú nhảy đầu, tay chèo E cho cú nhảy cuối.](figs/03-vi.svg)

Đọc ngược lại cũng được. Lấy một đường bất kỳ xuống viên đá trống, ta biết ngay ai ngồi trên thuyền, và số người ấy đúng bằng hai. Vậy mỗi đội có đường riêng, mỗi đường có đội riêng, không bên nào thừa ra. Hai nhóm ghép được với nhau như thế thì nhiều bằng nhau, và ta còn chẳng cần đếm. Chương 1 gọi cách ghép ấy là một song ánh.

::: {.verse}
**Năm người trên bến**

| Năm người trên bến ngồi trông,
| "Đi không?" Người lắc: "Tôi không đi thuyền."
| Người sau gật, đứng lên liền,
| Trái rồi sang phải, tới phiên thứ ba.
| Hai người rẽ sóng đi xa,
| Cứ nhìn đường xuống biết là những ai.
:::

## Hỏi người cuối cùng

Còn một lý do thứ hai, và lý do này chẳng cần đến bậc thang. Hãy chỉ hỏi tay chèo E.

Nếu E đi, thuyền còn một chỗ, dành cho một trong bốn người kia. Có $4$ đội như vậy: AE, BE, CE, DE. Nếu E không đi, cả hai chỗ thuộc về bốn người kia, và có $6$ đội: AB, AC, AD, BC, BD, CD. Tất cả là $4+6=10$.

![Hình 4. Mười đội chèo chia làm hai nhóm. Đội nào bên trái cũng có E, còn bên phải không đội nào có E.](figs/04-vi.svg)

Vậy số đội chèo cũng theo đúng quy luật cộng của các viên đá. Các nhà toán học gọi quy luật ấy là **quy tắc Pascal**. Hai bên mép cũng khớp: thuyền không có chỗ ngồi nào thì chỉ có một cách xếp, là không ai đi, còn thuyền đủ chỗ cho tất cả thì cũng chỉ có một cách. Đó là các số một ở mép.

Bây giờ hãy đi xuống từng bậc. Ở bậc $0$, viên đá và số đội chèo khớp nhau. Bậc $1$ làm ra từ bậc $0$ theo cùng một quy tắc ở cả hai bên, nên cũng khớp. Rồi đến bậc $2$, và cứ thế xuống mãi. Viên đá ở bậc $n$, vị trí $k$ mang đúng số đội $k$ người chọn từ $n$ tay chèo.

Số này viết là $\binom nk$, đọc là "tổ hợp chập $k$ của $n$". Với viên đá trống,

$$\binom52=\binom41+\binom42=4+6=10.$$

Nếu thuyền có nhiều chỗ hơn số tay chèo thì không đội nào ngồi kín được. Vậy $\binom56=0$, và đó là số $0$ đầu tiên bên phải bậc $5$ trong Hình 1. Các số $0$ bên trái cho biết không có đội nào ít hơn không người.

## Một viên đá dưới nước

Buổi chiều, bà cụ chỉ cây chổi ra phía cảng. Bậc thang còn kéo dài xuống dưới mặt nước. Viên đá ở bậc $10$, vị trí $4$ mang số mấy?

Theo quy luật cộng thì phải tính hết các bậc phía trên. Với đội chèo thì có lối tắt, đã tìm ra ở chương 2. Hãy xếp bốn người trong mười tay chèo vào bốn chỗ ngồi có đánh số. Chỗ thứ nhất có mười người để chọn, chỗ thứ hai chín, rồi tám, rồi bảy, và $10\cdot9\cdot8\cdot7=5040$. Nhưng trong một đội chèo, chỗ ngồi không có số. Bốn người ngồi vào bốn chỗ được theo $4\cdot3\cdot2\cdot1=24$ thứ tự, nên mỗi đội đã bị đếm $24$ lần.

$$\binom{10}4=\frac{10\cdot9\cdot8\cdot7}{4\cdot3\cdot2\cdot1}=\frac{5040}{24}=210$$

| Câu hỏi | Cách tìm con số | Trả lời |
|---|---|---|
| Có bao nhiêu đường xuống viên đá này? | Cộng hai viên ngay trên, hết bậc này đến bậc khác | $210$ |
| Có bao nhiêu đội bốn người chọn từ mười người? | Chọn có thứ tự, rồi chia cho $24$ | $210$ |

![Hình 5. Bậc 10 nằm dưới nước. Nhờ đếm đội chèo mà biết con số, chẳng ai phải lặn xuống.](figs/05-vi.svg)

Hai dòng cho cùng một số, vì cả hai cùng đếm những đội chèo ấy.

Các viên đá còn hiện ra khi ta nhân các dấu ngoặc với nhau. Trước hết hãy lấy hai dấu ngoặc thôi:

$$(1+x)(1+x)=1\cdot1+1\cdot x+x\cdot1+x\cdot x=1+2x+x^2.$$

Từ mỗi dấu ngoặc, ta lấy số $1$ hoặc chữ $x$. Trước $x$ có số $2$, vì chữ $x$ có thể lấy từ dấu ngoặc đầu hoặc từ dấu ngoặc sau. Các số $1$, $2$, $1$ chính là bậc $2$. Với năm dấu ngoặc, số đứng trước $x^2$ cho biết có bao nhiêu cách lấy chữ $x$ từ đúng hai trong năm dấu ngoặc. Đó lại là mười đội chèo, chỉ thay tay chèo bằng dấu ngoặc.

## Con đường đã đi

Bà cụ khắc số $10$, thổi sạch bụi đá, rồi quét bụi xuống tận mép nước. Alice ngồi cao hơn một chút, nhìn dọc theo một đường chéo: $1$, $3$, $6$, $10$. Viên kế tiếp trên đường chéo ấy nằm ở bậc $6$ và mang số $15$. Cô cộng cả năm số lại, được $35$. "Ở bậc $7$ có một viên mang số $35$ đấy," bà cụ nói, vì các viên đá dưới nước bà đều thuộc lòng.

![Hình 6. Đường chéo của Alice đi xuống về bên trái. Từ viên cuối, một cú nhảy sang phải dẫn tới số 35.](figs/06-vi.svg)

Đó là tình cờ, hay lại có một đội chèo đứng đằng sau?

## Bí mật toán học

> **Định nghĩa.** Cho $n$ và $k$ là các số tự nhiên (kể cả $0$). **Hệ số nhị thức** $\binom nk$ là số cách chọn $k$ phần tử từ $n$ phần tử khác nhau mà không kể thứ tự. Mỗi cách chọn như vậy là một **tổ hợp chập $k$ của $n$**.
>
> **Quy tắc Pascal.** Với $n\ge1$ và $k\ge1$ ta có
>
> $$\binom nk=\binom{n-1}{k-1}+\binom{n-1}k.$$
>
> **Hai mép.** Với mọi $n$ ta có $\binom n0=\binom nn=1$. Nếu $k>n$ thì $\binom nk=0$.
>
> **Công thức.** Với $0\le k\le n$ ta có
>
> $$\binom nk=\frac{n!}{k!\,(n-k)!}.$$
>
> **Đường xuống.** Có đúng $\binom nk$ dãy gồm $n$ cú nhảy trong đó $k$ cú sang phải và $n-k$ cú sang trái.
>
> **Cả một bậc.** Với mọi $n$ ta có
>
> $$\binom n0+\binom n1+\dots+\binom nn=2^n.$$
>
> Ký hiệu $\binom nk$ đọc là "tổ hợp chập $k$ của $n$", trong sách phổ thông thường viết là $C_n^k$. Ký hiệu $n!$ (giai thừa) là tích các số nguyên từ $1$ đến $n$, chẳng hạn $4!=24$, còn $0!$ bằng $1$. Công thức chính là phép tính trong truyện viết dưới dạng khác: trong $\frac{10!}{4!\,6!}$, số $6!$ khử hết các thừa số từ $6$ xuống $1$, và còn lại $\frac{10\cdot9\cdot8\cdot7}{4!}$. Trong quy tắc Pascal, số thứ nhất ở vế phải đếm các cách chọn có chứa một phần tử định trước, số thứ hai đếm các cách chọn không chứa phần tử ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hệ số nhị thức | Con số ở bậc $n$, vị trí $k$ | Đếm số cách chọn $k$ từ $n$ |
| Đường xuống | Một dãy cú nhảy sang trái và sang phải | Biến một cách chọn thành một đường vẽ được |
| Song ánh | Mỗi đội chèo có đường riêng | Cho thấy hai số bằng nhau mà không cần đếm |
| Quy tắc Pascal | Hỏi một tay chèo: đi hay ở? | Dựng cả một bậc từ bậc ngay trên |
| Công thức | Viên đá dưới nước | Tính một số, không cần các bậc phía trên |

## Thử nghĩ xem

1. Tay chèo E bị ốm và ở nhà. Còn lại bao nhiêu đội hai người, và con số ấy nằm ở đâu trên bậc thang?
2. Giả sử chưa biết viên đá nào trên bậc $5$. Làm sao vẫn chắc rằng ở đó không có số nào vượt quá $32$?
3. Hai viên đá ở vị trí $2$ của bậc $5$ và bậc $6$ mang số $10$ và $15$. Tổng của chúng là $25=5\cdot5$. Vì sao đó không phải là tình cờ? Gợi ý: một bảng năm hàng, năm cột có $25$ ô.

::: {.answers}
**Lời giải.** 1. Còn sáu đội, vì cả hai tay chèo lúc này đều lấy từ bốn người kia. Đó là viên đá ở bậc $4$, vị trí $2$, tức là viên ở ngay phía trên bên phải của viên mang số $10$. 2. Các số trên bậc này đếm đường xuống, và mỗi đường trong $32$ đường chỉ kết thúc ở một viên đá. Vậy cả bậc cộng lại là $32$, và không số nào lớn hơn được. 3. Xét ô ở hàng $i$ và cột $j$. Nếu $i<j$ thì hai số ấy là một cách chọn hai số từ năm số, và có $10$ ô như vậy. Phía dưới đường chéo cũng có $10$ ô, thêm $5$ ô trên đường chéo là $15$. Đó cũng là $\binom62$, vì theo quy tắc Pascal $\binom62=\binom51+\binom52=5+10$. Bảng không còn ô nào khác, nên $10+15=25$. Với $n$ hàng thì cũng làm như thế, và $\binom n2+\binom{n+1}2=n^2$.
:::

## Ghi chú lịch sử

**Tam giác có trước Pascal.** Năm 1261, thầy giáo Trung Quốc Dương Huy (Yang Hui) viết một cuốn sách về một tập bài toán cổ, bộ Cửu chương toán thuật. Trong sách có hình tam giác vẽ đến hàng thứ sáu: 1, 6, 15, 20, 15, 6, 1. Ông nói mình học được điều đó từ một cuốn sách của Giả Hiến (Jia Xian), người sống trước ông khoảng hai trăm năm và bản gốc đã thất lạc. Blaise Pascal viết cuốn Luận về tam giác số học sau Dương Huy khoảng bốn trăm năm. Các nhà sử học của trang MacTutor viết rằng Pascal không phải người đầu tiên nghiên cứu tam giác này, và công trình của ông về đề tài ấy là quan trọng nhất. Ngày nay tam giác mang tên ông trong nhiều ngôn ngữ, và mỗi hàng mới vẫn được làm ra từ hàng trên bằng phép cộng.

*Nguồn: MacTutor, "Yang Hui", "Jia Xian" và "Blaise Pascal", https://mathshistory.st-andrews.ac.uk/Biographies/Yang_Hui/, https://mathshistory.st-andrews.ac.uk/Biographies/Jia_Xian/ và https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/*
