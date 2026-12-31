---
title: Chủ nhật trên gác phơi
form: 2
quote: "Tìm thấy trong túi quần, đã giặt cùng với quần: hai con xúc xắc. Chúng không còn gì để nói."
by: "Sổ đồ bỏ quên của nhà giặt"
---

Hai con xúc xắc giặt xong thì sạch bong, không còn một chấm nào.

Chúng là của ông chủ quán trọ bên kia kênh. Ông bỏ quên chúng trong túi quần, và hôm thứ Bảy thì cái quần được đem giặt. Tối nào ông cũng chơi một trò chỉ tính tổng của hai con xúc xắc, và sáu giờ chiều Chủ nhật ông sẽ sang lấy. Bà thợ giặt đang ngủ nướng. Trên gác phơi có mấy dải giấy, một lọ sơn đen, một chiếc mũ cũ và cả một ngày rảnh rỗi.

"Tớ sơn xong một con rồi," Oliver nói. "Chỉ có điều tớ quên không xem một con cũ trước." Sáu mặt con xúc xắc của cậu ghi $1$, $2$, $2$, $3$, $3$ và $4$, và sơn đã khô.

Họ ở trên gác cho đến khi ông chủ quán gõ cửa. Trang này kể lại những việc họ đã làm, để bạn cũng làm được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: hai dải giấy

Bạn cần hai dải giấy và một cây bút chì. Trên mỗi dải, kẻ ba ô bằng nhau. Ghi $3$, $1$, $2$ vào các ô của dải thứ nhất. Đó là một sợi dây có các kẹp số $0$, $1$ và $2$, đếm từ trái sang. Sợi dây thứ hai có các thẻ $2$, $1$, $1$. Ghi nó lên dải thứ hai, nhưng quay ngược lại: $1$, $1$, $2$. Bây giờ kẹp số $0$ của nó nằm ở bên phải.

1. Đặt dải thứ hai bên dưới dải thứ nhất, lệch hẳn về bên trái, sao cho chỉ có ô cuối của nó nằm dưới ô đầu của dải thứ nhất.
2. Nhân các cặp số nằm trên dưới nhau rồi cộng các tích. Ghi tổng lại.
3. Đẩy dải dưới sang phải một ô và làm lại như thế. Sau năm bước thì hai dải đã đi qua hết nhau.

![Hình 1. Năm bước của hai dải giấy. Ở mỗi bước, nhân dọc theo các cột được tô rồi cộng lại.](figs/01-vi.svg)

Hãy tìm năm tổng ấy trước khi đọc tiếp. Rồi viết chúng thành một hàng, tổng cuối cùng viết đầu tiên. Sau đó lấy một tờ giấy khác và tính $213\cdot112$ theo cách bạn học ở trường.

| Bước | Các tích | Tổng |
|---:|---|---:|
| 1 | $3\cdot2$ | 6 |
| 2 | $3\cdot1+1\cdot2$ | 5 |
| 3 | $3\cdot1+1\cdot1+2\cdot2$ | 8 |
| 4 | $1\cdot1+2\cdot1$ | 3 |
| 5 | $2\cdot1$ | 2 |

Viết từ tổng cuối cùng trở lên thì được $2$, $3$, $8$, $5$, $6$. Mà $213\cdot112=23\,856$. Oliver lật hai dải giấy lên xem ai đã mách cho chúng.

Lý do nằm ngay trên dải thứ nhất. Số $213$ gồm ba đơn vị, một chục và hai trăm. Đó là dây $3+x+2x^2$ tại $x=10$, còn $112$ là dây $2+x+x^2$ tại $x=10$. Hai dải giấy cho ra tích của hai dây, và tại $x=10$ thì giá trị của tích ấy bằng tích của hai số. Ở đây không dây nào đứt được, vì dây nào cũng có hạn. Hóa ra ai từng đặt tính nhân ở trường cũng đã nhân những sợi dây mà không hay.

Ở trường còn thêm một việc. Số trên thẻ có thể lớn hơn $9$, còn một chữ số thì không. Lấy $14\cdot27$. Hai dây là $4+x$ và $7+2x$, và tích có các thẻ $28$, $15$ và $2$. Mười đơn vị là một chục, nên thẻ $28$ giữ lại $8$ và gửi $2$ sang kẹp kế tiếp. Ở trường ta nói: viết $8$, nhớ $2$. Ở kẹp sau, $15+2=17$, viết $7$, nhớ $1$. Cuối cùng là $2+1=3$. Kết quả là $378$.

![Hình 2. Các thẻ của tích khi nhân 14 với 27. Mỗi kẹp giữ lại chữ số cuối và gửi phần còn lại sang kẹp kế tiếp.](figs/02-vi.svg)

### Thí nghiệm thứ hai: con xúc xắc thứ hai

Bây giờ đến việc của ông chủ quán. Hai con xúc xắc có $6\cdot6=36$ cách gieo, vì mặt nào cũng được tính riêng, kể cả khi hai mặt ghi cùng một số. Với hai con xúc xắc thường, các tổng từ $2$ đến $12$ lần lượt có $1,2,3,4,5,6,5,4,3,2,1$ cách gieo. Con của Oliver có các mặt $1,2,2,3,3,4$. Nếu sơn con thứ hai như một con thường thì có $5$ cách gieo ra tổng $4$ chứ không phải $3$, còn tổng $12$ thì không bao giờ ra. Ông chủ quán chơi một tối là biết ngay.

Oliver định cạo lớp sơn đi. Alice thì muốn biết có cần phải cạo không đã. *Có thể sơn sáu mặt của con thứ hai sao cho mỗi tổng có đúng số cách gieo như với hai con xúc xắc thường không?* Mỗi mặt ghi một số nguyên từ $1$ trở lên, và một số có thể ghi trên nhiều mặt. Các số không nhất thiết phải dừng ở $6$.

Bạn hãy đoán trước xem có làm được không, rồi mới thử. Nếu đọc trên màn hình, bạn đổi các mặt bằng nút bấm. Nếu đọc trên giấy, dưới hình có một cách không cần đến may rủi.

::: {.play #second-die}
![Hình 3. Con xúc xắc của Oliver và con còn trống. Các khung cho biết trong 36 cách gieo, mỗi tổng phải có bao nhiêu cách.](figs/03-vi.svg)

Làm trên giấy: phải chia một sợi dây cho một sợi dây. Con xúc xắc của Oliver là dây $x+2x^2+2x^3+x^4$. Ở kẹp số $0$ nó có số $0$, mà dây như thế thì không có nghịch đảo. Nhưng ta có thể dời nó về phía cửa sổ một kẹp, và dời cả dây của các tổng một kẹp. Con thứ hai vẫn như cũ, còn dây của Oliver bây giờ bắt đầu bằng số $1$. Vậy chia được. Khi làm từng bước thì cứ để hai dây ở chỗ cũ cũng được. Gọi $b_1,b_2,b_3,\dots$ là các thẻ của con thứ hai: $b_1$ cho biết có mấy mặt ghi số $1$, và cứ thế tiếp. Tích phải có các thẻ $1,2,3,4,5,6,5,4,3,2,1$ ở các kẹp từ số $2$ đến số $12$. Đi lần lượt từng kẹp, như khi tìm nghịch đảo. Ở kẹp số $2$ chỉ có $1\cdot b_1$, và nó phải bằng $1$. Ở kẹp số $3$ có $1\cdot b_2+2\cdot b_1$, và nó phải bằng $2$. Ở kẹp số $4$ có $1\cdot b_3+2\cdot b_2+2\cdot b_1$, và nó phải bằng $3$. Từ kẹp số $5$ trở đi có bốn số hạng. Cứ làm tiếp cho đến khi sơn đủ sáu mặt, rồi kiểm tra những kẹp còn lại.
:::

### Thí nghiệm thứ ba: bốn mươi lượt, bốn lá thăm

Ghi các số từ $1$ đến $4$ lên bốn lá thăm rồi bỏ vào một chiếc mũ. Không nhìn, rút từng lá một và xếp thành hàng trên bàn. Rồi đếm chỗ từ trái sang: một, hai, ba, bốn. Lá nào nằm ở chỗ mang đúng số của nó thì là lá đúng chỗ. Ghi lại có mấy lá đúng chỗ rồi bỏ cả bốn lá vào mũ. Làm như thế bốn mươi lượt. Có thêm một người ghi hộ thì nhanh hơn. Nếu đủ kiên nhẫn, bạn hãy làm lại với mười ba lá thăm.

Hãy đoán trước. Trong bốn mươi lượt, có mấy lượt không lá nào đúng chỗ? Số lá đúng chỗ không bao giờ bằng mấy? Và trung bình mỗi lượt có mấy lá đúng chỗ?

Chuyện này, bốn cái móc hôm thứ Sáu đã cho biết trước. Trong $24$ thứ tự, $9$ thứ tự không có lá nào đúng chỗ, $8$ thứ tự có một lá, $6$ thứ tự có hai lá và $1$ thứ tự có cả bốn. Số $8$ là do có $4$ cách chọn lá đúng chỗ, rồi ba lá kia có $2$ cách để cùng sai chỗ. Số $6$ là do có $6$ cách chọn hai lá đúng chỗ, rồi hai lá kia buộc phải đổi chỗ cho nhau. Bốn mươi lượt thì gấp $\frac{40}{24}$ lần.

Với mười ba lá thăm, khoảng $\frac1e$ số lượt không có lá nào đúng chỗ. Muốn có đúng một lá thì có $13$ cách chọn lá ấy, và $W_{12}$ thứ tự cho các lá còn lại. Mà $\frac{13\cdot W_{12}}{13!}=\frac{W_{12}}{12!}$, và số này cũng xấp xỉ $\frac1e$.

| Số lá đúng chỗ | 0 | 1 | 2 | 3 | từ 4 trở lên |
|---|---:|---:|---:|---:|---:|
| Bốn lá, dự đoán | 15 | 13,3 | 10 | 0 | 1,7 |
| Bốn lá, một buổi tối | 12 | 15 | 10 | 0 | 3 |
| Mười ba lá, dự đoán | 14,7 | 14,7 | 7,4 | 2,5 | 0,8 |
| Mười ba lá, một buổi tối | 18 | 8 | 10 | 2 | 2 |

(Ở trang này máy tính rút thăm thay người, bằng số ngẫu nhiên. Buổi tối của bạn sẽ ra những con số khác.)

![Hình 4. Bốn mươi lượt với bốn lá thăm và bốn mươi lượt với mười ba lá. Khung là số dự đoán, cột đặc là một buổi tối. Các con số là của cột đặc.](figs/04-vi.svg)

Với bốn lá thăm thì không bao giờ có đúng ba lá đúng chỗ. Nếu ba lá đã nằm đúng chỗ thì chỉ còn một chỗ trống cho lá thứ tư, mà chỗ ấy lại là chỗ của nó.

Bây giờ hãy đếm gộp tất cả các lá đúng chỗ. Tối hôm ấy, bốn mươi lượt với bốn lá có $15+2\cdot10+4\cdot3=47$ lá đúng chỗ. Với mười ba lá, hai lượt ở cột cuối mỗi lượt có bốn lá, nên tất cả là $8+2\cdot10+3\cdot2+4\cdot2=42$. Vậy cả hai lần, trung bình mỗi lượt có hơn một lá một chút. Dự đoán thì là đúng một lá, và trong mũ có bao nhiêu lá thăm cũng vậy. Mỗi lá trong bốn lá nằm đúng chỗ trong $6$ của $24$ thứ tự, vì khi ấy ba lá kia còn xếp được theo $3!=6$ thứ tự. Tất cả là $4\cdot6=24$ lần đúng chỗ trong $24$ thứ tự. Với $n$ lá thì có $n\cdot(n-1)!$ lần đúng chỗ trong $n!$ thứ tự, và hai số này bằng nhau.

## Câu đố

Các câu 5, 6 và 7 khó hơn những câu khác.

1. Nhân $52\cdot34$ bằng hai dải giấy. Ba tấm thẻ ghi số mấy, và phải nhớ bao nhiêu sang kẹp kế tiếp?
2. Có bao nhiêu cách trả $100$ xu bằng các đồng $1$ và $2$? Sợi dây nào có đáp số ở kẹp số $100$?
3. Alice nhân dây $x+x^2$ với $\frac1{(1-x)^3}=1+3x+6x^2+10x^3+\cdots$. Các kẹp từ số $0$ đến số $4$ có gì, và bạn đoán kẹp số $n$ có gì? Chia thêm một lần cho $1-x$ thì được gì?
4. Một sợi dây bắt đầu bằng $0$ và $1$. Sau đó, mỗi thẻ bằng $4$ lần thẻ đứng ngay trước nó trừ đi $3$ lần thẻ đứng trước nữa. Hãy tìm nhãn, tách nhãn ra, rồi đọc thẻ ở kẹp số $10$.
5. Có mười bốn cách treo bốn chiếc áo giống nhau lồng trong nhau. Hãy xếp chúng theo số áo treo thẳng lên sào. Có bao nhiêu cách để số áo ấy là một, hai, ba, bốn? Sợi dây nào có đáp số cho trường hợp hai chiếc?
6. Bà thợ giặt tìm thấy thêm hai mảnh giấy trên nắp hộp tiền. "Không trả bằng đồng xu nào có giá trị chia hết cho $3$." "Đừng bao giờ đặt xuống ba đồng xu giống nhau." Với $6$ xu, hai mảnh này có cho cùng số cách trả không? Còn với mọi hóa đơn?
7. Bốn chiếc áo có tên được bỏ vào một giỏ đỏ, một giỏ trắng và một giỏ xanh. Giỏ đỏ phải có một số chẵn áo, và $0$ cũng là số chẵn. Có bao nhiêu cách?
8. Oliver mượn lại cái tay quay. Cậu treo dây có các thẻ $0,1,2,3,4,\dots$ và đặt $x=\frac1{10}$. Cái cân chỉ bao nhiêu? Máy tính bỏ túi của cậu hiện $0{,}123456790\ldots$ Số $8$ đi đâu mất rồi?
9. Có loại xúc xắc bốn mặt, ghi các số từ $1$ đến $4$. Oliver đã sơn một con thành $1,2,2,3$. Phải ghi gì lên con thứ hai để mỗi tổng có đúng số cách gieo như với hai con thường cùng loại?

::: {.answers}
**Lời giải.**

1. Hai dây là $2+5x$ và $4+3x$. Các thẻ là $2\cdot4=8$, rồi $2\cdot3+5\cdot4=26$, rồi $5\cdot3=15$. Viết $8$. Với $26$ thì viết $6$, nhớ $2$, và $15+2=17$. Vậy tích là $1768$.
2. Đó là dây $\frac1{(1-x)(1-x^2)}$. Có thể lấy từ $0$ đến $50$ đồng $2$ rồi trả phần còn lại bằng đồng $1$, nên có $51$ cách.
3. Các kẹp có $0,1,4,9,16$. Ở kẹp số $1$ chỉ có số $1$. Từ kẹp số $2$ trở đi, thẻ ở kẹp số $n$ là tổng của hai thẻ trên dây $\frac1{(1-x)^3}$, ở các kẹp số $n-2$ và $n-1$: đầu tiên là $1+3$, rồi $3+6$, rồi $6+10$. Thẻ của $\frac1{(1-x)^3}$ ở kẹp số $n$ có công thức $\binom{n+2}2$, nên tổng ấy là $\frac{n(n-1)}2+\frac{(n+1)n}2=n^2$. Chia thêm một lần cho $1-x$ thì được tổng dồn của các số chính phương, $0,1,5,14,30$.
4. Lấy sợi dây, bớt đi $4x$ lần chính nó rồi cộng thêm $3x^2$ lần chính nó, thì chỉ còn số $1$ ở kẹp số $1$. Vậy nhãn là $\frac{x}{1-4x+3x^2}=\frac{x}{(1-x)(1-3x)}$. Với dây pha $A\cdot3^n+B$, kẹp số $0$ và số $1$ cho $A+B=0$ và $3A+B=1$, nên $A=\frac12$ và $B=-\frac12$. Thẻ ở kẹp số $n$ là $\frac{3^n-1}2$. Ở kẹp số $10$ là $29\,524$.
5. Lần lượt có $5$, $5$, $3$ và $1$ cách, tất cả là $14$. Một chiếc áo treo trên sào, kể cả mọi thứ lồng trong nó, là dây $xC$. Hai chiếc như thế cạnh nhau là $x^2C^2$, và ở kẹp số $4$ của dây này có tấm thẻ ở kẹp số $2$ của $C\cdot C$, tức là $1\cdot2+1\cdot1+2\cdot1=5$.
6. Có, mỗi mảnh cho bảy cách. Mảnh thứ nhất cho phép $5+1$, $4+2$, $4+1+1$, $2+2+2$, $2+2+1+1$, $2+1+1+1+1$ và sáu đồng $1$. Mảnh thứ hai cho phép $6$, $5+1$, $4+2$, $4+1+1$, $3+3$, $3+2+1$ và $2+2+1+1$. Với hóa đơn nào cũng thế. Theo mảnh thứ hai, dây của đồng $k$ là $1+x^k+x^{2k}=\frac{1-x^{3k}}{1-x^k}$. Các ngoặc với $3$, $6$, $9$ và cứ thế tiếp có cả ở trên lẫn ở dưới, nên triệt tiêu. Ở đây cái lò phải nấu ba đồng giống nhau thành một.
7. Một giỏ có số chẵn áo thì chỉ giữ lại các thẻ ở kẹp chẵn của dây $E$. Đó là $\frac12(E(x)+E(-x))$, vì các thẻ ở kẹp lẻ triệt tiêu. Hai giỏ kia gộp lại là $E(2x)$. Tích là $\frac12(E(3x)+E(x))$, nên có $\frac{3^4+1}2=41$ cách.
8. Đó là dây $\frac x{(1-x)^2}$. Nó chịu được mọi $x$ nằm giữa $-1$ và $1$, và tại $\frac1{10}$ giá trị của nó là $\frac1{10}:\frac{81}{100}=\frac{10}{81}$. Thẻ ở kẹp số $n$ rơi vào chữ số thứ $n$ sau dấu phẩy. Kẹp số $10$ có số $10$, không vừa một chữ số, nên nó gửi $1$ sang chữ số đứng trước. Ở đó là số $9$. Nó thành $10$, giữ lại $0$ và gửi $1$ sang số $8$. Vậy số $8$ vẫn còn đó, nhưng trên máy tính nó đã thành số $9$.
9. Với hai con thường loại này, các tổng từ $2$ đến $8$ lần lượt có $1,2,3,4,3,2,1$ trong $16$ cách gieo. Con đã sơn là $x+2x^2+x^3$. Chia ra thì được $x+2x^3+x^5$. Vậy con thứ hai có các mặt $1,3,3,5$.

*Con xúc xắc thứ hai của ông chủ quán.* Làm được. Kẹp số $2$ cho $b_1=1$, rồi kẹp số $3$ cho $b_2=0$. Sau đó là $b_3=1$, $b_4=1$, $b_5=1$, $b_6=1$, $b_7=0$ và $b_8=1$. Vậy các mặt là $1,3,4,5,6,8$, và các kẹp số $10$, $11$, $12$ cũng khớp. Không có cách nào khác, vì ở mỗi kẹp chỉ có một thẻ mới là chưa biết.
:::

## Sổ tay của cả chương

Năm giờ chiều, Alice chép cả tuần lên một dải giấy, và dải giấy vừa đủ dài.

| Truyện | Câu hỏi | Viết ra điều gì | Kết quả | Cẩn thận |
|---|---|---|---|---|
| 1. Hai bó | Có bao nhiêu cặp cỡ $n$? | Mỗi kẹp một thẻ, $a_0+a_1x+a_2x^2+\cdots$ | Tích: kẹp thì cộng, thẻ thì nhân | Đừng nhân dọc theo từng kẹp |
| 2. Con tem | Dây dài vô tận sao nằm vừa một cái nhãn? | $(1-x)(1+x+x^2+\cdots)=1$ | $\frac1{1-x}$, và chia cho $1-x$ thì ra tổng dồn | Thẻ $0$ ở kẹp số $0$: không có nghịch đảo |
| 3. Kẹp năm mươi | Ngoài xa có số mấy? | Dây trừ đi các bản dời của nó | Một phân thức, tách theo các ngoặc | Ngoặc lặp hai lần thì thêm thừa số $n+1$ |
| 4. Áo trong áo | Nếu một vật gồm hai vật nhỏ hơn cùng loại? | $C=1+xC^2$ | Một căn bậc hai, và $\frac1{n+1}\binom{2n}n$ | Đoán từ bốn số đầu thì đến năm chiếc áo có thể sai |
| 5. Ngày trả công | Có mấy cách trả $n$ xu? | Mỗi đồng một thừa số $\frac1{1-x^k}$ | Ngoặc triệt tiêu, hai số cách bằng nhau | $5+1$ và $1+5$ là một cách trả |
| 6. Bốn cái móc | Nếu các vật có tên? | Các thẻ $\frac{a_n}{n!}$ | Phép nhân cũ tự chọn luôn các tên | Cuối cùng nhân với $n!$ |
| 7. Tay quay | $x$ có thể là một số không? | Ranh giới $R$ | Bên trong, nhãn cho đúng giá trị | Bên ngoài, dây đứt |

Dưới bảng, cô ghi điểm chung của cả bảy truyện: hãy nói xem một vật được ghép từ những vật nhỏ hơn như thế nào, rồi viết lại đúng câu ấy bằng các sợi dây. "Và" là phép nhân. "Hoặc" là phép cộng, nếu không vật nào thuộc cả hai loại. Sau đó tính với các sợi dây, và cuối cùng đọc một tấm thẻ.

::: {.verse}
**Và, hoặc**

| Gặp chữ *hoặc* thì cộng,
| Gặp chữ *và* thì nhân.
| Khi cộng phải xem lại:
| Đừng đếm trùng hai lần.
|
| Áo khâu tên trong cổ:
| Chia thẻ trước là xong.
| Dây theo một quy tắc:
| Dời, trừ, gần sạch không.
|
| Cuối cùng chỉ còn lại
| Một tấm thẻ trên tay.
| Kẹp dù xa mấy nữa
| Cũng đọc được hôm nay.
:::

Sáu giờ, ông chủ quán trọ đến. Ông gieo hai con xúc xắc hai mươi lần trên cái bàn vẫn để là quần áo và rất hài lòng với các tổng. Xong xuôi ông mới nhìn đến các mặt.

"Tại giặt đấy ạ," bà thợ giặt nói, rồi đưa cho ông cái quần.

## Cánh cửa tiếp theo

Tối Chủ nhật phà không chạy. Nhưng Ada, Ben, Cora và Dirk đã sang lấy áo cho ngày thứ Hai, và bây giờ họ muốn về nhà ở bờ bên kia. Bên cầu tàu có mấy chiếc thuyền nhỏ, chèo bằng tay. Thuyền nào cũng như thuyền nào, chẳng chiếc nào có tên hay có số.

Ai đi với ai? Cora muốn chèo cùng Ada. Ben đòi một thuyền riêng để còn hát. Dirk bảo cả bốn người ngồi chung một thuyền là xong, khỏi lôi thôi. Họ đứng trên cầu tàu, thử hết cách xếp này đến cách xếp khác, còn trời thì tối dần.

"Đây là mấy cái giỏ hôm thứ Sáu," Oliver nói. "Bốn chiếc áo, ba cái giỏ, không giỏ nào trống, ba mươi sáu cách."

Alice lắc đầu. Mỗi cái giỏ có màu riêng, nên nói được giỏ nào là giỏ nào. Ở đây thì chẳng ai nói được thuyền nào là thuyền thứ nhất. Mà cần mấy chiếc thuyền, họ cũng chưa biết.

![Hình 5. Bốn người có tên, và những chiếc thuyền giống hệt nhau.](figs/05-vi.svg)

Sợi dây đã đếm những chiếc áo có tên. Vậy có bao nhiêu cách chia những người có tên thành các nhóm?
