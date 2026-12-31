---
title: Nửa công việc, hai lần
form: 2
quote: "Ở đây không ai phải làm cả công việc. Vì thế chúng tôi mới đông đến ngần này."
by: "Một thư ký của Phòng Chia Đôi, tầng ba, cửa thứ hai bên trái"
---

Phòng Chia Đôi mở cửa lúc chín giờ, và chín giờ năm phút thì chật ních. Oliver mượn được nhà kho bỏ không cao bảy tầng, rồi thuê hết những ai đang đứng chờ phà. Còn cậu làm giám đốc, ngồi trên tầng cao nhất. Cửa phòng nào cũng treo bản nội quy.

*Hãy làm phần việc của mình. Sau đó đưa một nửa tập giấy cho một thư ký tầng dưới, nửa kia cho một thư ký khác. Nếu tập giấy chỉ có một tờ thì làm phần việc của mình rồi nghỉ.*

Đơn đặt hàng đầu tiên là một tập 64 tờ giấy cần đóng dấu. Oliver đóng một dấu lên cả tập, vì đó là phần việc của cậu, rồi gửi cho hai thư ký ở tầng dưới mỗi người 32 tờ. Hai người ấy cũng làm y như vậy. Ở tầng thấp nhất có 64 thư ký, mỗi người một tờ.

![Hình 1. Bảy tầng của Phòng Chia Đôi. Mỗi thư ký có hai thư ký ở tầng dưới.](figs/01-vi.svg)

Cả nhà có $1+2+4+8+16+32+64=127$ thư ký và tốn 127 con dấu. Trước khi có Phòng Chia Đôi, một người đóng 64 tờ giấy hết 64 con dấu. Chẳng bớt được chút công nào, mà phà thì đã rời bến không có khách.

::: {.verse}
**Bài ca Phòng Chia Đôi**

| Việc này tớ cắt làm đôi,
| Cắt thêm lần nữa, cứ ngồi cắt thôi.
| Cộng vào mới thấy, than ôi,
| Nửa này nửa nọ gộp rồi vẫn nguyên.
| Nửa thì ít thật, đừng quên
| Còn kia nửa nữa nằm bên đợi làm.
:::

Ấy thế mà hôm qua, chia đôi đã biến 17 giờ thành 42 phút. Khi nào chia đôi có ích, khi nào không?

## Hàng nặng nằm ở đâu

Bác hoa tiêu đến để phàn nàn chuyện mất khách, rồi ở lại xem. Cả đời bác đã xếp hàng lên không biết bao nhiêu thuyền, và trước một chuyến hàng, điều đầu tiên bác hỏi là: chỗ nặng nằm ở trên, ở dưới, hay chỗ nào cũng như nhau? Với tòa nhà này bác cũng hỏi thế. Hôm ấy có ba đơn đặt hàng, và mỗi đơn quy định phần việc riêng của một thư ký theo một kiểu.

- **Một dấu.** Mỗi thư ký đóng một dấu lên cả tập, dù tập dày đến đâu.
- **Từng tờ.** Mỗi thư ký đóng một dấu lên từng tờ trong tập. (Trộn phiếu chính là như thế: vòng nào cũng phải đi qua tất cả các tờ.)
- **Tờ nào cũng gặp tờ nào.** Mỗi thư ký kẻ một bảng, mỗi tờ trong tập có một hàng và một cột, rồi đóng dấu vào từng ô. Với $n$ tờ thì hết $n^2$ dấu.

Alice đếm số dấu của từng tầng.

| Tầng, tính từ trên | Thư ký và số tờ | Một dấu | Từng tờ | Tờ gặp tờ |
|---|---|---:|---:|---:|
| 1 | 1 người, 64 tờ | 1 | 64 | 4096 |
| 2 | 2 người, 32 tờ | 2 | 64 | 2048 |
| 3 | 4 người, 16 tờ | 4 | 64 | 1024 |
| 4 | 8 người, 8 tờ | 8 | 64 | 512 |
| 5 | 16 người, 4 tờ | 16 | 64 | 256 |
| 6 | 32 người, 2 tờ | 32 | 64 | 128 |
| 7 | 64 người, 1 tờ | 64 | 64 | 64 |
| tổng cộng | 127 người | 127 | 448 | 8128 |

![Hình 2. Vẫn tòa nhà ấy, ba lần. Độ dài mỗi thanh là số dấu của một tầng, mỗi tòa nhà vẽ theo một tỉ lệ riêng.](figs/02-vi.svg)

Ở tòa nhà thứ nhất, chỗ nặng nằm dưới cùng. Những việc nhỏ thì rất nhỏ, nhưng có đến 64 việc, trong khi tất cả các tầng trên cộng lại chỉ có 63 dấu.

Ở tòa nhà thứ hai, tầng nào cũng nặng như nhau, vì các thư ký trên một tầng cầm cả thảy 64 tờ. Vậy chỉ cần đếm số tầng rồi nhân.

Ở tòa nhà thứ ba, chỗ nặng nằm trên cùng. Số tờ còn một nửa thì số ô chỉ còn một phần tư, và hai phần tư là một nửa. Vậy tầng nào cũng chỉ nặng bằng nửa tầng ngay trên. Tòa nhà có thêm bao nhiêu tầng đi nữa, tất cả cộng lại vẫn chưa đến hai lần tầng trên cùng, vì mỗi tầng mới chỉ lấp được một nửa của phần còn thiếu.

![Hình 3. Một nửa, một phần tư, một phần tám và cứ thế, không bao giờ lấp quá thêm một ô.](figs/03-vi.svg)

Tập giấy dày gấp đôi thì tòa nhà thêm một tầng. Với 128 tờ, ba đơn hàng tốn 255, 1024 và 32 640 dấu. Đơn thứ nhất thành gấp đôi, đơn thứ ba thành gấp bốn, còn đơn thứ hai thì hơn gấp đôi một chút. $n$, $n^2$ và $n\log n$ lớn lên đúng kiểu như vậy.

## Một con số quyết định

Đâu phải tòa nhà nào cũng có hai thư ký dưới mỗi cửa, và đâu phải phần nào cũng là một nửa. Vậy cứ cho mỗi thư ký chuyển đi $a$ phần, mỗi phần có kích cỡ $\frac1b$ của tập đang cầm, và phần việc riêng của một thư ký cầm $n$ tờ là $n^d$ dấu. Ở đơn hàng thứ ba, $a=2$, $b=2$ và $d=2$.

So với tầng thứ nhất, tầng thứ hai nặng bao nhiêu? Ở đó có $a$ thư ký, mỗi người phải đóng $\left(\frac nb\right)^d$ dấu. Cộng lại là

$$a\cdot\left(\frac nb\right)^d=\frac a{b^d}\cdot n^d$$

Vậy đi xuống một tầng thì sức nặng được nhân với $r=\frac a{b^d}$. Xuống tầng tiếp theo cũng thế, vì cửa nào cũng treo cùng một bản nội quy. Trong ba đơn hàng, $r$ lần lượt là 2, 1 và $\frac12$. Chỉ một con số này đã cho biết chỗ nặng nằm ở đâu.

- **$r$ nhỏ hơn 1.** Chỗ nặng nằm trên cùng. Tất cả các tầng cộng lại không quá tầng trên cùng nhân với một hệ số cố định, nên công việc là $\Theta(n^d)$.
- **$r$ bằng 1.** Tầng nào cũng nặng như nhau. Công việc là $n^d$ nhân với số tầng, tức là $\Theta(n^d\log n)$.
- **$r$ lớn hơn 1.** Chỗ nặng nằm dưới cùng. Nhìn từ dưới lên, tầng nào cũng nhẹ hơn tầng ngay dưới theo cùng một hệ số, nên tất cả cộng lại không quá tầng thấp nhất nhân với một hệ số cố định. Công việc lớn bằng số việc nhỏ nhất, sai khác một hệ số.

Có bao nhiêu việc nhỏ nhất? Tầng nào cũng có số thư ký gấp $a$ lần tầng trên. Nếu phải chia $n$ cho $b$ đúng $k$ lần mới còn 1 thì có $a^k$ việc. Quy tắc gồm ba trường hợp này gọi là **định lý thợ**, tiếng Anh là master theorem.

## Một người bị cho nghỉ

Đơn hàng cuối cùng thì nhỏ. Có 47 chiếc thuyền phải nộp phí, mỗi chiếc 63 xu. Oliver rất hài lòng, vì số cũng cắt ra được: 47 là 40 và 7, 63 là 60 và 3. Thế là có bốn tích nhỏ cho bốn thư ký.

$$\begin{gathered}4\cdot6=24,\quad4\cdot3=12,\quad7\cdot6=42,\quad7\cdot3=21\\2400+120+420+21=2961\end{gathered}$$

![Hình 4. Tiền phí là một hình chữ nhật có hai cạnh 47 và 63. Hai ô ở giữa đi với nhau.](figs/04-vi.svg)

Với những số dài hơn thì cứ thế mà làm. Tích của hai số có $n$ chữ số thành bốn tích của những số ngắn bằng một nửa, và phần việc riêng của mỗi thư ký là khoảng $n$ bước để viết và cộng. Vậy $a=4$, $b=2$, $d=1$ và $r=2$. Chỗ nặng nằm dưới cùng, và ở đó có $4^k$ thư ký khi $n=2^k$. Đó là $2^k\cdot2^k=n^2$. Ở trường, ta nhân từng chữ số của số này với từng chữ số của số kia, cũng ra $n^2$. Cả tòa nhà lại chẳng bớt được chút công nào.

"Vậy thì trong bốn người phải cho một người nghỉ," giám đốc nói.

Oliver chỉ nghĩ đến tiền lương. Nhưng giáo sư Abel, người đã chờ phà từ chín giờ sáng, ngẩng lên khỏi tờ báo và hỏi: số 12 và số 42, cần biết riêng từng số để làm gì?

Chẳng để làm gì cả. Cả hai đều có một số 0 theo sau, và rốt cuộc chỉ cần tổng của chúng, $12+42=54$. Có thể tìm tổng của hai tích mà dùng ít hơn hai phép nhân không? Alice cộng trước, nhân sau: $4+7=11$, $6+3=9$ và $11\cdot9=99$. Cả bốn tích nhỏ đều nấp trong một tích này, vì phần nào của 47 cũng gặp phần nào của 63.

$$(4+7)(6+3)=4\cdot6+4\cdot3+7\cdot6+7\cdot3$$

Số 24 và số 21 đã biết rồi, vì đằng nào cũng phải tính. Còn lại $99-24-21=54$. Vậy ba tích là đủ: 24, 21 và 99. Và $2400+540+21=2961$, đúng như trước.

![Hình 5. Tòa nhà có bốn thư ký dưới mỗi cửa, và tòa nhà chỉ có ba, với những số có 8 chữ số.](figs/05-vi.svg)

Bây giờ phải cộng nhiều hơn trước, nhưng cộng là phần việc riêng, và phần việc riêng chỉ làm đổi hệ số đứng trước $n$. Còn số thư ký dưới mỗi cửa là 3 thay vì 4, và điều đó có tác dụng lại từ đầu ở mỗi tầng. Với $n=2^k$ chữ số thì phải cắt $k$ lần, và thay vì $4^k$ việc nhỏ nhất, bây giờ chỉ có $3^k$.

| Chữ số | Số lần cắt | Dùng bốn tích | Dùng ba tích |
|---:|---:|---:|---:|
| 2 | 1 | 4 | 3 |
| 8 | 3 | 64 | 27 |
| 64 | 6 | 4096 | 729 |
| 1024 | 10 | 1 048 576 | 59 049 |

Bây giờ $r=\frac32$, nên chỗ nặng vẫn nằm dưới cùng, và công việc lớn lên như $3^k$ khi $n=2^k$. Viết thành lũy thừa của $n$ thì đó là $n^{\log_23}$, với $\log_23\approx1{,}585$. (Cả $3^k$ lẫn $n^{\log_23}$ đều có logarit cơ số 2 là $k\log_23$, nên chúng bằng nhau.) Cho một thư ký nghỉ mà đổi được cả số mũ. Có một điều ta tạm tin: một tổng như $4+7$ có thể dài hơn hai phần của nó một chữ số, và chuyện ấy không làm thay đổi kết quả. Với những số ngắn thì chẳng bõ công, cứ nhân như ở trường.

Vậy câu trả lời cho Oliver là: chia đôi chỉ đỡ công khi số việc nhỏ ít hơn ta tưởng, hoặc khi ghép các phần lại dễ hơn là làm cả công việc một lần. Với một tập giấy mà tờ nào cũng cần một dấu thì không có cả hai điều ấy.

## Con đường đã đi

![Hình 6. Từ Phòng Chia Đôi đến người thư ký được nghỉ.](figs/06-vi.svg)

::: {.verse}
**Chỗ nặng nằm đâu**

| Xuống dưới mà nhẹ dần,
| Tầng trên gánh gần hết.
| Tầng nào cũng bằng nhau,
| Đếm tầng là sẽ biết.
|
| Xuống dưới mà nặng thêm,
| Phần nhiều nằm dưới đáy.
| Đáy có bao việc con,
| Công tốn chừng ngần ấy.
:::

Đến trưa thì Phòng Chia Đôi đóng cửa, vì phà đã quay lại đón khách. Bác hoa tiêu phải tự mình ra khơi, mang cho mỗi đảo một thứ, và trên bàn bác có một tấm hải đồ ghi số phút của từng lối nước. Một tập giấy thì cắt đôi được, một con số cũng cắt đôi được. Nhưng đường ngắn nhất tới từng đảo là đường nào, và phải tìm theo thứ tự nào?

## Bí mật toán học

> **Chia để trị:** chia một bài toán thành nhiều phần, giải từng phần cũng bằng cách ấy, rồi ghép các lời giải lại.
>
> Nếu có $a$ phần kích cỡ $\frac nb$, còn việc chia và ghép tốn $n^d$ bước, sai khác một hệ số cố định, thì
> $$T(n)=a\,T\!\left(\frac nb\right)+c\,n^d$$
>
> **Định lý thợ:** đặt $r=\dfrac a{b^d}$.
> $$\begin{aligned}r<1:&\quad T(n)=\Theta(n^d)\\r=1:&\quad T(n)=\Theta(n^d\log n)\\r>1:&\quad T(n)=\Theta(n^{\log_ba})\end{aligned}$$
>
> **Ba tích thay cho bốn:**
> $$ad+bc=(a+b)(c+d)-ac-bd$$

Cách đọc các ký hiệu: $T(n)$ là số bước với kích cỡ $n$, còn $c$ là một số dương cố định. Ở đây $n$ là lũy thừa của $b$ để lần chia nào cũng hết, và khi đó $n^{\log_ba}$ chính là số việc nhỏ nhất $a^k$. Nếu bài toán lớn hơn không bao giờ cần ít bước hơn thì kết quả đúng cho cả những kích cỡ khác, vì kích cỡ nào cũng nằm giữa hai lũy thừa của $b$. Trong dòng cuối, $a$, $b$, $c$, $d$ là các phần của hai số, chẳng hạn 4, 7, 6, 3. Quy tắc này không dùng được cho mọi trường hợp: phần việc riêng phải là một lũy thừa của $n$, và các phần phải có cùng kích cỡ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chia để trị | Bản nội quy trên mỗi cửa | Biến một việc lớn thành nhiều việc nhỏ |
| Công việc của một tầng | Những thanh dài ngắn trong tòa nhà | Thấy thời gian đi đâu mất |
| Số $r$ | Đi từ tầng này xuống tầng dưới | Một con số cho biết là trường hợp nào |
| Chỗ nặng nằm dưới | 64 thư ký, mỗi người một tờ | Khi ấy số phần quyết định tất cả |
| Ba tích | Người thư ký được nghỉ | Nhân những số dài nhanh hơn |

## Thử nghĩ xem

1. Một thư ký đóng $n^2$ dấu rồi chuyển đi bốn nửa. Đó là trường hợp nào, và công việc lớn lên ra sao? Còn nếu chuyển đi tám nửa?
2. Với những bảng số vuông, gọi là ma trận, cách nhân ở trường cần 8 tích có kích cỡ bằng một nửa. Volker Strassen tìm ra một cách chỉ cần 7, và phần việc riêng là $n^2$. Mỗi cách có $r$ bằng bao nhiêu, và ra lũy thừa nào?
3. Trong tìm kiếm nhị phân, ta nhìn một lần rồi chuyển đi một nửa. Khi ấy $a$, $b$, $d$ và $r$ bằng bao nhiêu, và định lý thợ nói gì?

::: {.answers}
**Lời giải.** 1. $r=\frac44=1$, nên tầng nào cũng nặng như nhau và công việc là $\Theta(n^2\log n)$. Với tám nửa thì $r=2$, và công việc cỡ $8^k=n^3$. 2. $r=\frac84=2$ và $r=\frac74$. Hai lũy thừa là $n^{\log_28}=n^3$ và $n^{\log_27}\approx n^{2{,}807}$. 3. $a=1$, $b=2$, $d=0$, nên $r=1$. Tầng nào cũng nặng như nhau, mỗi tầng một lần nhìn, và công việc là $\Theta(\log n)$.
:::

## Ghi chú lịch sử

**Một tuần mùa thu.** Từ khoảng năm 1956, nhà toán học Andrei Kolmogorov phỏng đoán rằng nếu không kể hệ số thì không thể nhân những số dài với ít hơn $n^2$ bước. Mùa thu năm 1960, ông nói điều ấy trong một xê-mi-na ở Đại học Moskva. Anatoly Karatsuba bắt đầu suy nghĩ, và trong vòng một tuần đã tìm ra một cách chỉ cần $n^{\log_23}$ bước, sai khác một hệ số. Sau buổi tiếp theo, Karatsuba kể cho Kolmogorov, và Kolmogorov rất bối rối, vì điều này trái với phỏng đoán của ông. Đến buổi sau nữa, chính Kolmogorov trình bày cách nhân ấy, rồi xê-mi-na kết thúc luôn ở đó. Năm 1962, một bài báo ngắn về cách nhân này được in với tên tác giả là Karatsuba và Ofman. Người viết bài là Kolmogorov, và Karatsuba chỉ biết đến khi được đưa cho những bản in riêng.

*Nguồn: A. A. Karatsuba, The complexity of computations, Proceedings of the Steklov Institute of Mathematics 211, 1995, trang 172 và 173.*
