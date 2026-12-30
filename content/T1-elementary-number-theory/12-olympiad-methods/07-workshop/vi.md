---
title: Xưởng thử dưới mái chuông
form: 2
quote: "Khách được sờ vào mọi thứ, trừ đáp số."
by: "Giấy dán trên cửa phòng chuông"
---

Sáng hôm sau, khi mười hai quả chuông đã kêu xong, tháp đồng hồ để ngỏ cửa. Mười hai ổ khóa nằm trong giỏ, ổ nào cũng còn cắm chìa, còn con mèo thì dọn vào ở trong chiếc túi rỗng. Bà Quennadom đã về nhà ngủ. Trên chiếc bàn dưới các sợi dây, bà để lại ba thứ cho người nào leo lên đến đây: một bộ bánh xe, một cái đĩa có một hạt nho khô, và một mẩu giấy ghi hai con số.

## Phòng thí nghiệm

### 1. Bánh xe nào nói không?

Tổng của các lập phương hay các bình phương không dừng được ở mọi chỗ trên bánh xe. Nếu một con số dừng ở khe hở thì nó không phải là một tổng như thế, có thử những số lớn hơn cũng không đổi được. Nhưng trước hết phải tìm đúng bánh xe. Dưới đây có năm câu đố và mười lăm bánh xe, từ 2 đến 16 răng.

::: {.play #pick-wheel}
![](figs/01-vi.svg)

**Với mỗi câu đố, hãy tìm bánh xe nhỏ nhất nói không.** Năm câu đố là: Số 1732 có là tổng của hai lập phương không? Số 1003 có là tổng của ba lập phương không? Số 2027 có là tổng của hai bình phương không? Số 4007 có là tổng của ba bình phương không? Số 33 có là tổng của ba lập phương không? Câu nào cũng cho dùng cả số âm. Hãy nói to tên một bánh xe trước khi quay đến chiếc ấy. Hình vẽ cho một câu đố thứ sáu làm ví dụ: số 21 có là tổng của hai bình phương không? Bánh xe 9 nói không.

Trên giấy thì làm thế này. Chọn một bánh xe $m$ răng, vẽ một vòng tròn có các chỗ từ $0$ đến $m-1$. Tính lập phương (hoặc bình phương) của các số từ $0$ đến $m-1$ rồi lấy số dư khi chia cho $m$. Cộng hai số dư, hoặc ba, theo mọi cách có thể, và tô màu những chỗ mà tổng dừng lại. Sau đó chia con số của câu đố cho $m$. Nếu số dư rơi vào chỗ có màu, bánh xe này không nói được gì, bạn lấy chiếc khác. Nếu nó rơi vào chỗ trắng, bánh xe đã nói không, và bạn xong việc.
:::

Đoán xong rồi hãy đọc tiếp. Đây là tất cả những bánh xe đến 16 răng nói không.

| Câu đố | Những bánh xe nói không | Chiếc nhỏ nhất cho thấy |
|---|---|---|
| 1732, hai lập phương | 7, 9, 14 | Dừng ở 3, mà hai lập phương chỉ đến được 0, 1, 2, 5, 6 |
| 1003, ba lập phương | 9 | Dừng ở 4, mà ba lập phương không đến được 4 và 5 |
| 2027, hai bình phương | 4, 8, 12, 16 | Dừng ở 3, mà hai bình phương chỉ đến được 0, 1, 2 |
| 4007, ba bình phương | 8, 16 | Dừng ở 7, chỗ duy nhất ba bình phương không đến được |
| 33, ba lập phương | không có | |

Câu cuối cùng là một cái bẫy. Không bánh xe nào nói không với 33, và một bánh xe nghìn răng cũng vậy. Vì 33 *đúng là* tổng của ba lập phương. Andrew Booker tìm ra chúng năm 2019, mỗi số có 16 chữ số. Đã có một lời giải thì lời giải ấy dừng ở đâu đó trên từng bánh xe, và chỗ ấy phải sáng.

Cũng có thể thấy rằng bánh xe 14 và 12 chẳng có gì mới. Bánh xe 14 nói không vì trong 14 có số 7, còn trong 8, 12 và 16 có số 4. Riêng với 4007 thì số 4 chưa đủ, phải cần đến bánh xe 8, và trong 16 cũng có số 8.

### 2. Hạt nho khô đi dạo

Bạn cần một cái đĩa, ít giấy, một cây bút chì và một hạt nho khô. Vẽ lên giấy một mặt số có $9$ chỗ, đánh số từ $0$ đến $8$, rồi đặt hạt nho vào số $1$. Bây giờ cứ gấp đôi: từ $1$ sang $2$, từ $2$ sang $4$, từ $4$ sang $8$. Từ $8$ thì đến $16$, mà trên mặt số này đó là $7$. Đi tiếp cho đến khi hạt nho tới một chỗ nó đã từng đứng. Sau đó làm lại với mặt số $10$ chỗ và $12$ chỗ. Trên mặt số nào thì hạt nho về được số $1$?

![Hình 1. Hạt nho trên ba mặt số. Những chỗ màu xanh là đuôi, hạt nho chỉ qua một lần. Những chỗ màu cam là vòng.](figs/02-vi.svg)

| Số chỗ trên mặt số | 7 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|
| Đuôi | 0 | 0 | 1 | 0 | 2 |
| Vòng | 3 | 6 | 4 | 10 | 2 |

Trên mặt số $7$, $9$ và $11$, hạt nho về được nhà, và độ dài của vòng là cấp của $2$. Trên mặt số $10$ và $12$, nó không gặp lại số $1$ nữa. Gấp đôi xong thì được số chẵn, mà trên mặt số có số chỗ chẵn thì số ấy vẫn chẵn, vì mỗi vòng trọn bớt đi một số chẵn. Thế là mất hẳn đường về $1$. Số chỗ của mặt số có mấy thừa số 2 thì đuôi dài bấy nhiêu bước: $10=2\cdot5$ có một, $12=2\cdot2\cdot3$ có hai. Đó là vì mỗi lần gấp đôi lại thêm một thừa số 2, mà bớt đi một vòng trọn thì không mất thừa số 2 nào của mặt số. Trên mặt số $12$, hai số $1$ và $2$ có chưa đến hai thừa số 2. Sau chúng chỉ còn các bội của $4$, nên hạt nho gặp $1$ và $2$ một lần rồi thôi.

Với mặt số $16$, có bốn thừa số 2 và không có gì khác, bạn thử nói trước xem chuyện gì sẽ xảy ra. Hạt nho đi $1,2,4,8,0$ rồi đứng yên ở $0$, vì hai lần $0$ vẫn là $0$. Vậy đuôi dài $4$ và vòng dài $1$. Xong xuôi thì được ăn hạt nho.

### 3. Trò ảo thuật với hai con số

Trò này cần hai tờ giấy và một người nữa cùng chơi. Người ấy nghĩ thầm một số nguyên $k$ từ $2$ đến $5$ và không nói ra. Trên tờ giấy giấu kín, viết $k$ trước, rồi viết $k\cdot k\cdot k$. Sau đó, mỗi số mới tính từ hai số cuối: *lấy $k\cdot k$ nhân với số cuối, rồi trừ đi số đứng trước nó*. Muốn dừng lúc nào cũng được, miễn là có ít nhất hai số. Người ấy chỉ cho bạn xem hai số cuối cùng, chẳng hạn $240$ và $2133$. Làm sao tìm ra $k$?

Bạn lấy số lớn chia cho số nhỏ rồi làm tròn lên thành số nguyên. Đó là $k\cdot k$. Ở đây $2133:240$ xấp xỉ $8{,}9$, làm tròn thành $9$, vậy $k=3$.

![Hình 2. Hai dãy số với k = 2 và k = 3. Dưới mỗi số có ghi cách tính ra nó.](figs/03-vi.svg)

Các số trong dãy chính là các vũ công của bà Lennadom. Hai số đứng cạnh nhau $a$ và $b$ luôn thỏa mãn $a^2+b^2=k^2(ab+1)$, và số tiếp theo là người song sinh của số đứng trước. Hai người song sinh cộng lại thì bằng $k^2$ lần số đứng giữa họ. Vì thế số lớn chia cho số nhỏ mà bạn được xem bằng $k^2$ bớt đi một phân số nằm giữa $0$ và $1$. Nếu phép chia không có dư thì người chơi cùng đã dừng ngay ở hai số đầu tiên, và bạn khỏi phải làm tròn. Cặp $5$ và $125=5\cdot5\cdot5$ là một cặp như thế.

## Câu đố

Ba câu đầu chỉ cần một dụng cụ. Đến hai câu cuối thì bạn nên có một cái ghế và một ấm trà.

1. Với những $n$ nào từ $1$ đến $12$ thì $2^n-1$ là bội của $5$?
2. Có thể chia $2^{27}+1$ cho $3$ bao nhiêu lần liên tiếp? Còn số viết bằng hai mươi bảy chữ số $9$ thì sao?
3. Hai số $2$ và $5$ là nghiệm của $x^2+y^2+1=3xy$. Hãy tìm thêm hai nghiệm nữa mà không phải thử từng số.
4. Số $2^{10}-1$ bằng $3\cdot11\cdot31$. Trong các số nguyên tố ấy, số nào không là ước của bất kỳ số nào từ $2^1-1$ đến $2^9-1$? Lần kế tiếp số ấy xuất hiện là ở $2^n-1$ nào?
5. Số $2015$ có thể là tổng của mười bốn lũy thừa bậc bốn không? Hãy thử bánh xe $16$.
6. Cho $n>1$ và $n$ là ước của $3^n-1$. Chứng minh rằng $n$ chẵn.
7. Với những số nguyên $x\ge1$ nào thì $2^x+1$ là số chính phương?
8. Ta biết $171=9\cdot19$ và $2^9+1=513=3\cdot171$. Chứng minh rằng $171$ là ước của $2^{171}+1$ mà không cần tính dài.
9. Đây là câu đố của năm 1986. Cho $d$ là số nguyên dương. Chứng minh rằng $2d-1$, $5d-1$ và $13d-1$ không bao giờ cùng là số chính phương. Trước hết hãy dùng bánh xe $8$ để biết $d$ lẻ hay chẵn.

::: {.answers}
**Lời giải.**

1. Với $4$, $8$ và $12$. Trên mặt số $5$, các lũy thừa của $2$ dừng ở $2,4,3,1$, nên chúng đứng ở $1$ khi $n$ là bội của $4$.
2. Bốn lần, vì độ sâu ban đầu là $1$, thêm ba nhờ $27=3^3$. Số thứ hai là $10^{27}-1$. Ở đây $10-1=9$ đã có hai thừa số 3, nên được $2+3=5$ lần.
3. Giữ một số, đổi số kia. Tổng hai nghiệm bằng $3$ lần số được giữ lại. Giữ $5$ thì $2$ đổi thành $15-2=13$. Giữ $13$ thì $5$ đổi thành $39-5=34$. Vậy $(5,13)$ và $(13,34)$ là nghiệm.
4. Đó là $11$. Số $3$ đã có trong $2^2-1$, còn $31$ chính là $2^5-1$. Cấp của $2$ modulo $11$ là $10$, nên $11$ trở lại trong $2^{20}-1$.
5. Không. Trên bánh xe $16$, một lũy thừa bậc bốn dừng ở $0$ hoặc $1$, nên tổng của mười bốn số như thế dừng ở $14$ hoặc sớm hơn. Còn $2015=16\cdot125+15$ dừng ở $15$.
6. Gọi $p$ là ước nguyên tố nhỏ nhất của $n$. Nó không phải là $3$, vì $3^n-1$ không là bội của $3$. Cấp của $3$ modulo $p$ là ước của $n$ và nhỏ hơn $p$, nên bằng $1$. Khi đó $p$ là ước của $3-1=2$, vậy $p=2$.
7. Chỉ có $x=3$, với $8+1=9$. Từ $2^x=(y-1)(y+1)$ ta được hai lũy thừa của $2$ cách nhau $2$. Đó là $2$ và $4$, vì nếu một số là $1$ thì số kia là $3$.
8. $171$ là bội lẻ của $9$, nên $2^{171}+1=(2^9)^{19}+1$. Trên mặt số có $2^9+1$ chỗ, $2^9$ là chỗ cuối cùng, ngay trước $0$, nên được tính như $-1$. Mà $(-1)^{19}+1=0$. Vậy $513$ là ước của $2^{171}+1$, mà $171$ là ước của $513$.
9. Giả sử cả ba đều là số chính phương. Số $2d-1$ lẻ, mà bình phương của số lẻ dừng ở $1$ trên bánh xe $8$, như $1$, $9$, $25$ và $49$. Đó là vì $(2k+1)^2=4k(k+1)+1$, mà trong hai số $k$ và $k+1$ có một số chẵn. Vậy $2d$ dừng ở $2$, và $d$ lẻ. Khi đó $5d-1$ và $13d-1$ là hai bình phương chẵn, $4u^2$ và $4w^2$. Hiệu của chúng là $8d=4(w^2-u^2)$, nên $w^2-u^2=2d$. Vì $d$ lẻ, số này dừng ở $2$ trên bánh xe $4$. Nhưng ở đó bình phương chỉ dừng ở $0$ hoặc $1$, nên hiệu hai bình phương dừng ở $0$, $1$ hoặc $3$. Mâu thuẫn.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Số chưa biết nằm ở số mũ. Khi nào lũy thừa quay về? | Sau $d$ bước, với $d$ là cấp, rồi ở mỗi bội của $d$ | Nếu cơ số và mặt số có ước chung lớn hơn 1 thì sinh ra cái đuôi |
| Số nguyên tố lẻ $p$ nằm sâu đến đâu trong $a^n-b^n$? | $v_p(a-b)+v_p(n)$ | Chỉ đúng khi $p$ là ước của $a-b$ mà không là ước của $a$, $b$. Số $2$ có quy tắc riêng |
| Hai số chưa biết bình phương lên. Còn nghiệm khác không? | Giữ một số, đổi số kia lấy người song sinh | Muốn đi xuống phải đổi số lớn hơn, và chân thang mỗi nơi một khác |
| Trong $2^n-1$ có số nguyên tố mới không? | Có, với mỗi $n$ từ $2$ trở lên, trừ $6$ | Số nguyên tố mới có thể là số nhỏ |
| Làm sao chỉ ra một điều không bao giờ xảy ra? | Tìm một bánh xe có khe hở | Chỗ sáng không chứng minh được gì |
| Một bình phương đứng cạnh một lũy thừa. Làm gì đây? | Viết $y^2-1=(y-1)(y+1)$ rồi chia các thừa số nguyên tố | Hai thừa số có thể cùng chẵn |
| Câu đố cần dụng cụ nào? | Xem số chưa biết đứng ở đâu và người ta hỏi gì | Nhiều câu cần hai dụng cụ, có câu không cần cái nào ở đây |

::: {.verse}
**Dặn người lên thang**

| Lên thang, rút một câu thôi,
| Ghé tai nghe thử, đừng ngồi giải ngay.
| Nếu nghe có tiếng vòng quay,
| Ngồi chờ, đếm đến đúng ngày nó về.
|
| Song sinh hai số đứng kề,
| Tiễn đi số lớn, chớ chê số còn.
| Đếm từng thừa số cỏn con.
| Dừng nơi khe hở thì bon xuống nhà.
|
| Thử rồi mà vẫn chưa ra
| Thì đem số nhỏ làm qua trước nào.
| Một xong, hai nữa, xem sao:
| Biết đâu câu lớn cũng chào thua ta.
:::

## Cánh cửa tiếp theo

Không có chiếu nghỉ thứ bảy. Cửa phòng chuông chỉ dẫn xuống, nên hai bạn đi xuống. Ở mỗi chiếu nghỉ, cầu thang có một ô cửa sổ, và từ mỗi ô Alice lại thấy một phần của vùng Đồi Chuông mà họ đã đi qua. Kia là ngọn tháp có những chiếc bàn tròn, nơi người ta đếm chuông theo vòng. Kia là trường dạy nhảy, là cái hang, là hai ngọn đồi có sương mù chen giữa. Xa hơn là phòng hồ sơ với hai cuốn sổ dày, sàn nhảy ghép từ hai hình vuông, xưởng bánh răng và thửa ruộng suýt vuông. Sau nữa là ngôi làng không có phân số một nửa, rồi con đường nhà cửa mỗi lúc một thưa, dẫn đến cánh cửa mang một con số.

![Hình 3. Mười hai chương trên một mặt số, ở giữa là những điều các chương ấy đã hỏi.](figs/04-vi.svg)

"Chỗ nào cũng hỏi cùng một điều," cô nói khi đến chiếu nghỉ thứ ba. Oliver muốn thấy điều ấy trên một ví dụ, mà ví dụ thì ở ngay tầng dưới. Trên bức tường ở đó là con số của ông Karrdom, $2^{729}+1$, dài 220 chữ số. Chưa ai trong họ đọc nó đến hết. Vậy họ biết gì về nó?

| Ta hỏi con số khổng lồ | Nó trả lời | Vì sao biết |
|---|---|---|
| Chữ số tận cùng là gì? | 3 | Các lũy thừa của 2 lần lượt tận cùng bằng 2, 4, 8, 6, mà 729 hơn một bội của 4 đúng một |
| Chia cho bảy thì dư mấy? | 2 | 729 là bội của 3, nên lũy thừa dừng ở 1 |
| Có bao nhiêu thừa số 3? | Đúng 7 | Một có sẵn, thêm sáu nhờ $729=3^6$ |
| Có phải số chính phương không? | Không | Bớt một thì được lũy thừa của 2, mà chỉ có $8+1$ là số chính phương (câu đố 7) |
| Có là tổng của hai bình phương không? | Không | 3 kém một bội của 4 đúng một, và số lần nó có mặt ở đây là số lẻ |

Hàng cuối là từ sàn nhảy hai hình vuông mà ra. Ở đó ta đã thấy rằng trong một tổng hai bình phương, một số nguyên tố như thế phải có mặt một số chẵn lần.

Đó là năm câu trả lời về một con số mà không ai tính ra. Chẳng câu nào cần biết nó lớn bao nhiêu. Và đó cũng là câu hỏi của cả cuốn sách: có thể biết gì về một số nguyên, nếu chỉ hỏi số nào là ước của nó và chia ra thì còn dư bao nhiêu? Biết được nhiều lắm. Thậm chí biết được rằng có những điều không số nào làm được, dù số thì vô tận, mà vẫn kịp về nhà ăn tối.

Cách ấy không cho ta biết tất cả. Số 114 có là tổng của ba lập phương hay không, tính đến tháng 12 năm 2026, chưa ai biết, trên những ngọn đồi này cũng như ở nơi khác. Bà Quennadom chỉ bảo rằng đó là một con số đáng mang theo khi đi đường xa.

Dưới chân tháp, con đường chạy ra ga. Oliver cho mọi thứ chạy qua bánh xe của mình, từ những bậc thang, đàn bò cho đến các toa tàu, và thứ nào cũng dừng ở một chỗ nào đó. Rồi sau màn sương có tiếng chuông. Nó ở rất xa, và họ không biết đó là chuông của ai. Oliver cất bánh xe vào túi. "Bao giờ nó quay lại?" cậu hỏi. Alice đã bắt đầu đếm.
