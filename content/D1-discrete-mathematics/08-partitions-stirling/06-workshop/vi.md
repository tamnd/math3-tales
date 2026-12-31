---
title: Xưởng thực hành trên cầu tàu
form: 2
quote: "Nhặt được bốn chiếc bánh, hơi nguội, có dính líu đến toán học. Mời chủ nhân đến nhận. Không đến cũng không sao."
by: "Giấy dán ở quầy đồ thất lạc của bến thuyền"
---

Chuyến cuối đã đi, và bà lái đò treo một ngọn đèn phía trên cái bàn bếp cũ ở cầu tàu. Trên bàn là những thứ Oliver giữ lại: một nắm đồng xu, tám tấm thẻ ghi các số từ $1$ đến $8$, ba cái túi giấy và bốn chiếc bánh. Alice góp thêm một con xúc xắc. Cả ba thí nghiệm đều có một câu để bạn đoán trước. Oliver đoán sai cả ba lần.

## Phòng thí nghiệm

### 1. Những đồng xu không chịu yên

Lấy mười đồng xu và xếp thành hàng như những chiếc thùng ở truyện 8.4, hàng dài nhất nằm dưới cùng. Một nước đi là thế này: lấy của mỗi hàng một đồng xu, rồi đem những đồng vừa lấy xếp thành một hàng mới. Sau đó sắp các hàng lại cho đúng thứ tự. Từ $7+3$ ta được $6+2$ và một hàng mới có hai đồng, tức là $6+2+2$. Số đồng xu lúc nào cũng là mười, nhưng đống xu đổi dạng.

::: {.play #coin-rows}
![](figs/01-vi.svg)

**Có lúc nào đống xu đứng yên không, và nếu có thì ở dạng nào?** Hãy nói điều bạn đoán, chọn một đống để bắt đầu, rồi đi từng nước một.

Không có máy thì làm trên bàn. Xếp mười đồng xu thành hàng và ghi đống xu thành một tổng. Lấy của mỗi hàng một đồng, xếp chúng thành một hàng mới. Ghi tổng mới. Cứ thế cho đến khi gặp một tổng đã ghi rồi, sau đó bắt đầu lại với một đống khác.
:::

Đây là kết quả. Đoán xong hãy đọc.

| Bắt đầu | Các đống đi qua | Số nước đi |
|---|---|---:|
| một hàng mười đồng | $10$, $9+1$, $8+2$, $7+2+1$, $6+3+1$, $5+3+2$, $4+3+2+1$ | 6 |
| $7+3$ | $7+3$, $6+2+2$, $5+3+1+1$, $4+4+2$, $3+3+3+1$, $4+2+2+2$, $4+3+1+1+1$, $5+3+2$, $4+3+2+1$ | 8 |
| năm hàng hai đồng | $2+2+2+2+2$, $5+1+1+1+1+1$, $6+4$, $5+3+2$, $4+3+2+1$ | 4 |
| mười hàng một đồng | trước hết thành một hàng mười đồng, rồi như trên | 7 |

Lần nào cũng kết thúc ở $4+3+2+1$, và cái cầu thang ấy đứng yên. Vì mỗi nước ta lấy đi chồng sát vách, gồm bốn đồng, rồi xếp thành hàng bốn. Các hàng cũ còn $3$, $2$ và $1$, và hàng một đồng thì biến mất.

Mười đồng xu có $42$ đống. Ta đã thử hết, và đống nào cũng dừng ở cái cầu thang, sau nhiều nhất $12$ nước đi. Với mười đồng xu, thế là xong. Với $15$ hay $21$ đồng xu điều này cũng đúng, nhưng phải có một chứng minh, và Jørgen Brandt đã công bố nó năm 1982. Còn với tám đồng xu thì sao? Câu ấy để dành cho phần câu đố.

### 2. Tám tấm thẻ và một vòng

Xáo tám tấm thẻ rồi xếp thành một dãy, mặt số ngửa lên. Chỗ thứ nhất là của người múa số $1$, chỗ thứ hai của người số $2$, và cứ thế. Tấm thẻ nằm ở một chỗ cho biết người ấy nắm tay trái của ai, như ở truyện 8.3. Bắt đầu từ người số $1$ và đi theo các tấm thẻ cho đến khi trở về. Vòng này có mấy người? Trước khi xáo thẻ, hãy đoán xem độ dài nào hay gặp nhất: ngắn, vừa vừa, hay cả tám người?

![Hình 1. Một ví dụ. Người 1 nắm tay người 5, người 5 nắm tay người 4, và người 4 lại nắm tay người 1. Các vòng khác cũng tìm như thế.](figs/02-vi.svg)

Hãy xáo chừng hai mươi lần và gạch một vạch cho mỗi độ dài. Bạn sẽ thấy chẳng độ dài nào trội hơn. Về lâu dài, cả tám độ dài đều hay gặp như nhau. Sách giáo khoa nói rằng chúng có khả năng xảy ra như nhau. Trong tám trường hợp thì có một trường hợp tấm thẻ đầu là số $1$, và khi đó vòng có độ dài một. Nếu là thẻ khác, ta đi tiếp đến chỗ của người ấy. Còn bảy tấm thẻ có thể nằm ở đó, và một trong số đó là số $1$. Vậy độ dài hai chiếm $\frac78\cdot\frac17=\frac18$ các trường hợp. Ở chỗ tiếp theo, phép tính là $\frac78\cdot\frac67\cdot\frac16=\frac18$, và cứ thế cho đến hết.

Còn cả điệu múa có mấy vòng? Trong tất cả $40\,320$ điệu múa của tám người, số vòng phân bố như sau.

| Số vòng | 1 | 2 | 3 | 4 | từ 5 trở lên |
|---|---:|---:|---:|---:|---:|
| Số điệu múa | 5040 | 13 068 | 13 132 | 6769 | 2311 |
| Trong một trăm | 12,5 | 32,4 | 32,6 | 16,8 | 5,7 |

Muốn biết trung bình thì không cần bảng. Khi mọi người vào múa lần lượt, người thứ $n$ có $n$ chỗ: đứng ngay sau một trong những người kia, hoặc xoay một mình. Trong $n$ trường hợp thì có một trường hợp thêm vòng mới. Vậy đây là số trung bình.

$$1+\tfrac12+\tfrac13+\tfrac14+\tfrac15+\tfrac16+\tfrac17+\tfrac18\approx2{,}72.$$

### 3. Chia bánh bằng xúc xắc

Ghi A, B và C lên ba cái túi. Với mỗi chiếc bánh trong bốn chiếc, hãy gieo xúc xắc: ra $1$ hoặc $2$ thì bánh vào túi A, $3$ hoặc $4$ thì vào B, $5$ hoặc $6$ thì vào C. Sau đó quên các tên đi, chỉ ghi lại đống bánh: $4$, $3+1$, $2+2$ hay $2+1+1$. Đổ bánh ra và làm lại. Đống nào hay gặp nhất? Oliver bảo có bốn đống thì mỗi đống chiếm một phần tư số lượt.

Hãy làm $27$ lượt. (Ai đói thì dùng hạt đậu thay bánh.) Trung bình sẽ như thế này.

| Đống | Số cách khi chỉ túi có tên | Số cách khi bánh cũng có tên | Trong 27 lượt |
|---|---:|---:|---:|
| $4$ | 3 | 3 | 1 |
| $3+1$ | 6 | 24 | 8 |
| $2+2$ | 3 | 18 | 6 |
| $2+1+1$ | 3 | 36 | 12 |

![Hình 2. Hai mươi bảy lượt, mỗi lượt một ô vuông. Các đống không hay gặp như nhau.](figs/03-vi.svg)

Mỗi chiếc bánh được gieo riêng, nên đối với con xúc xắc thì bánh nào cũng có tên, dù ta trông chúng giống hệt nhau. Chỉ có $81$ cách của ngăn kéo đầu tiên mới có khả năng xảy ra như nhau. Với $3+1$ có bốn cách chọn chiếc bánh lẻ và sáu cách chọn hai cái túi, thành ra $24$. Ngăn đầu của hàng cuối trong cái tủ nói đúng rằng có mấy đống. Còn mỗi đống hay gặp đến đâu lại là câu hỏi khác.

$27$ lượt của bạn khó mà ra đúng $1;8;6;12$. Bốn số bằng nhau thì không thể có, vì $27$ không chia hết cho $4$, và ngay cả bốn số gần bằng nhau cũng đã là rất lạ.

## Câu đố

Hai câu đầu chỉ cần các bảng trong chương. Từ câu thứ ba thì hãy lấy một tờ giấy.

1. Năm người khách đi trên đúng hai chiếc thuyền. Có bao nhiêu chuyến nếu hai thuyền giống hệt nhau, và bao nhiêu nếu một chiếc sơn đỏ, một chiếc sơn xanh?
2. Trong một khổ thơ năm câu, câu nào cũng phải vần với ít nhất một câu khác. Có bao nhiêu kiểu gieo vần?
3. Mười người lên chín chiếc thuyền giống hệt nhau, không thuyền nào trống. Mười người múa thành chín vòng. Vì sao hai số ấy bằng nhau, và đó là số nào?
4. Bốn người múa muốn sau hai tiếng trống ai cũng về chỗ cũ. Họ có thể nắm tay theo bao nhiêu cách, nếu như ở truyện 8.3 ai cũng được phép nắm tay chính mình?
5. Cước chở mười hai chiếc thùng là $12$ đồng, và có các đồng xu $1$, $2$ và $3$ đồng. Có bao nhiêu cách trả tiền, nếu không kể thứ tự? Bảng ở truyện 8.4 dừng lại ở tám thùng, nhưng hệ thức của nó thì còn dùng tiếp được.
6. Đó là ngăn nào, và có bao nhiêu cách? (a) Chọn ba trong tám con tem khác nhau để dán một lá thư. (b) Bỏ sáu chiếc chìa khóa khác nhau vào hai cái bát giống hệt nhau, không bát nào trống. (c) Treo bốn chiếc mũ khác nhau lên sáu cái móc có đánh số, mỗi móc nhiều nhất một chiếc.
7. Có bao nhiêu đống $12$ thùng gồm ba hàng dài ngắn khác nhau từng đôi một? Hãy lấy hai thùng của hàng dài nhất và một thùng của hàng giữa, rồi xem còn lại gì.
8. Hãy chơi trò đồng xu với tám đồng, bắt đầu từ một hàng. Chuyện gì xảy ra? Và với số đồng xu tùy ý, những đống nào đứng yên?
9. Bốn người đứng thành một hàng, ai cũng đang giận người bên cạnh. Hai người đứng cạnh nhau thì không chịu ngồi chung thuyền. Các thuyền giống hệt nhau. Hãy viết ra tất cả các chuyến. Kết quả là một số ở hàng của ba người. Đó có phải là tình cờ không?

::: {.answers}
**Lời giải.**

1. $S(5,2)=15$ và $2\cdot15=30$. Cả hai thuyền đều có người, nên sơn màu thì số chuyến gấp đôi.
2. Mười một. Cả năm câu cùng vần, đó là một kiểu, hoặc hai câu vần với nhau và ba câu kia vần với nhau. Chọn hai câu ấy có $\binom52=10$ cách.
3. Trong cả hai trường hợp có hai người ở cùng nhau, còn tám người kia mỗi người một nơi. Vòng hai người chỉ múa được một cách. Vậy chỉ phải chọn đôi ấy: $\binom{10}2=45$.
4. Vòng nào cũng có một hoặc hai người. Không có đôi nào: 1 cách. Một đôi: 6 cách. Hai đôi: 3 cách. Tất cả là 10.
5. Không đồng xu nào lớn hơn $3$. Lật nghiêng, đó là các đống $12$ thùng có nhiều nhất ba hàng. Một hàng: 1 cách. Hai hàng: hàng trên có từ $1$ đến $6$ thùng, 6 cách. Ba hàng: $p_3(12)=p_2(11)+p_3(9)=5+7=12$. Tất cả là $1+6+12=19$.
6. (a) Bi là ba dấu "được chọn" giống hệt nhau, hộp là tám con tem, nhiều nhất một: $\binom83=56$. (b) Chỉ bi có tên, ít nhất một: $S(6,2)=31$. (c) Cả hai đều có tên, nhiều nhất một: $6\cdot5\cdot4\cdot3=360$.
7. Còn lại một đống chín thùng có ba hàng, và mỗi đống như thế đến từ đúng một đống trong số kia. Vậy số cần tìm là $p_3(9)=7$, như ở truyện 8.4.
8. Sau $8$, $7+1$, $6+2$, $5+2+1$, đống xu đi vòng tròn mãi: $4+3+1$, $3+3+2$, $3+2+2+1$, $4+2+1+1$, rồi lại $4+3+1$. Những đống nào đứng yên? Trước hết hãy thử với $3+2+1$. Hàng $1$ biến mất, hàng $2$ thành hàng $1$ mới, hàng $3$ thành hàng $2$ mới, và hàng vừa xếp là hàng $3$. Bây giờ lấy một đống bất kỳ đứng yên. Mỗi nước đi thêm một hàng mới, nên phải có đúng một hàng biến mất, mà chỉ hàng $1$ đồng mới biến mất được. Vậy có đúng một hàng $1$ đồng. Sau nước đi vẫn có đúng một hàng như thế. Nếu nó không phải hàng vừa xếp thì trước đó nó là hàng $2$ đồng, nên có đúng một hàng $2$ đồng. Cũng như vậy, có đúng một hàng $3$ đồng, và cứ thế cho đến độ dài của hàng vừa xếp. Không thể có hàng nào dài hơn, vì khi ấy mỗi nước đi lại làm hàng dài nhất ngắn đi. Vậy chỉ những cái cầu thang mới đứng yên, với $1$, $3$, $6$, $10$, $15$ đồng xu, và cứ thế.
9. $13\mid24$, $13\mid2\mid4$, $14\mid2\mid3$, $1\mid24\mid3$ và $1\mid2\mid3\mid4$, tất cả là năm, và $B_3=5$. Không phải tình cờ. Gọi $q(n,k)$ là số chuyến như thế của $n$ người trên $k$ thuyền. Người cuối cùng lấy thuyền mới, hoặc ngồi ghép vào một trong $k$ thuyền có sẵn, trừ thuyền của người bên cạnh. Vậy $q(n,k)=(k-1)\,q(n-1,k)+q(n-1,k-1)$. Bây giờ trong hệ thức của truyện 8.1 hãy thay $n$ bằng $n-1$ và $k$ bằng $k-1$: $S(n-1,k-1)=(k-1)\,S(n-2,k-1)+S(n-2,k-2)$. Đó là cùng một hệ thức, và cả hai đều bắt đầu từ số $1$, một bên là một người trên một thuyền, một bên là không người nào, không thuyền nào. Vậy $q(n,k)=S(n-1,k-1)$. Với bốn người, đó là $1$, $3$ và $1$ chuyến có hai, ba và bốn thuyền, và cộng lại theo mọi $k$ thì được $B_{n-1}$.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Có bao nhiêu cách chia $n$ người vào $k$ thuyền không tên? | $S(n,k)=k\,S(n-1,k)+S(n-1,k-1)$ | Thuyền trống không được tính |
| Còn nếu số thuyền tùy ý? | Số Bell $B_n$, tổng của cả hàng | Một dãy nổi tiếng khác cũng bắt đầu bằng $1;1;2;5$, nhưng tiếp theo là $14;42$ |
| Có bao nhiêu điệu múa của $n$ người có $k$ vòng? | $c(n,k)=(n-1)\,c(n-1,k)+c(n-1,k-1)$ | Chiều có tính, chỗ bắt đầu thì không |
| Có bao nhiêu đống $n$ thùng có $k$ hàng? | $p_k(n)=p_{k-1}(n-1)+p_k(n-k)$ | Thùng không tên thì không tìm lại được |
| Quy tắc nào hợp với một câu hỏi? | Ba câu hỏi dẫn đến một trong mười hai ngăn | Có câu hỏi không vào ngăn nào |
| Khi nào được chia cho $n!$? | Khi thấy được cả $n!$ cách đổi tên | Hai hộp trống đổi tên thì chẳng ai thấy |

::: {.verse}
**Người đến sau cùng**

| Người sau xin ghép chỗ ngồi,
| Hoặc là thuyền mới đón mời bước lên.
| Vào vòng, nối gót người bên,
| Hoặc xoay một chỗ, chẳng phiền đến ai.
| Thùng kia chẳng rõ một, hai,
| Hỏi hàng trên: có còn dài nữa không?
| Muốn chia cho sáu, nhớ trông,
| Soi xem có bản nào cùng dạng nhau.
:::

## Cánh cửa tiếp theo

Bà lái đò định gấp sổ đi ngủ. Chuyến nào bà cũng đã ghi ai ngồi với ai, và bà nghĩ chẳng ai có thể hỏi thêm gì nữa. Nhưng bác thợ bánh, người lỡ chuyến cuối, lại hỏi thêm. Bác muốn nhắn một câu cho bác làm vườn. Bác chỉ quen bác thợ may. Bác thợ may còn quen bác làm vườn và bác thợ đồng hồ, còn bác thợ đồng hồ quen thêm cô đưa thư. Ở đây hễ người này quen người kia thì người kia cũng quen người này. Cô giáo dạy đàn thì mới đến thành phố.

![Hình 3. Bên trái: sáng nay ai ngồi với ai. Bên phải: ai quen ai. Ở đó phải vẽ hình gì?](figs/04-vi.svg)

Oliver thử xếp họ vào thuyền. Bác thợ bánh ngồi với bác thợ may, bác thợ may ngồi với bác làm vườn. Vậy cả ba chung một thuyền, nhưng khi đó chiếc thuyền lại nói rằng bác thợ bánh quen bác làm vườn, mà bác thợ bánh có quen đâu. "Vần với" ở truyện 8.2 thì chia được thành thuyền, còn "quen" thì không. Nó không truyền từ người này sang người kia: nó không bắc cầu.

Vậy mà lời nhắn của bác thợ bánh vẫn đến được chỗ bác làm vườn, qua bác thợ may. Alice lật sang trang mới và chấm sáu điểm, mỗi người khách một điểm. Họ đã hỏi ai ngồi với ai. Còn ai nối với ai thì vẽ thế nào?
