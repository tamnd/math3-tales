---
title: Khi hai lần đoán trùng nhau
form: 2
quote: "Tôi biết ngay mình thích lối nào chứ. Chỉ là tôi muốn xem hết các lối kia đã."
by: "Bà khách có khu vườn dài"
---

Có một bà khách không bao giờ quyết được việc gì, và bà có một khu vườn dài mười mét. Bà đã trả về bốn người làm vườn và một cái ao. Giờ bà muốn có một lối đi, nhưng trước khi chọn, bà phải xem tất cả các lối khác đã.

Mà nào chỉ có viên ngắn với viên dài. Đá dài bao nhiêu cũng được, một mét, hai mét, ba mét, cho đến cả một viên dài mười mét, miễn là chiều dài tính theo mét là số nguyên. Mọi lối đi có thể có phải được lát cạnh nhau trên bãi cỏ sau nhà. Ông thợ lát đường cắt được đá. Nhưng trước hết phải đặt mua, cho nên ông cần biết: gộp mọi lối lại thì hết bao nhiêu viên đá.

Ông còn tự tìm được một quy tắc nữa. Dùng mẹo mới của hôm trước, ông đi tìm hai lũy thừa thỏa mãn quy tắc ấy. Lần đầu ông được số 2. Ông tìm tiếp số thứ hai, và lại được số 2.

## Lối nào cũng có hai con

Alice muốn biết quy tắc ấy từ đâu ra. Họ bèn bắt đầu với những khu vườn ngắn. Dài một mét thì có một lối, gồm một viên. Dài hai mét thì có hai lối: hai viên một mét, hoặc một viên hai mét. Dài ba mét thì có bốn lối.

Làm sao đi từ các lối của một chiều dài sang các lối của chiều dài kế tiếp? Lấy một lối bất kỳ. Ta có thể đặt thêm vào cuối một viên mới dài một mét. Hoặc ta bỏ viên cuối đi, thay bằng một viên dài hơn một mét. Vậy lối nào cũng có hai con, và cả hai con đều dài hơn mẹ một mét.

![Hình 1. Một lối dài ba mét và hai con. Một con có thêm viên mới, con kia có viên cuối dài hơn.](figs/01-vi.svg)

Theo cách này, mỗi lối của chiều dài kế tiếp xuất hiện đúng một lần. Bởi lẽ cứ nhìn một lối là biết mẹ của lối ấy: chỉ việc cắt bớt một mét ở cuối. Viên cuối dài một mét thì mất hẳn, dài hơn thì ngắn lại. Ngoài ra không còn mẹ nào khác. Vậy cứ thêm một mét thì số lối gấp đôi, 1, 2, 4, 8, và với $n$ mét thì có $2^{n-1}$ lối.

![Hình 2. Gia đình các lối đi dài một, hai và ba mét. Mỗi nét nối một mẹ với một con.](figs/02-vi.svg)

Còn số viên đá? Một con có đúng số viên của mẹ. Con kia hơn mẹ một viên. Vậy tất cả các con cộng lại có gấp đôi số viên của các mẹ, thêm mỗi mẹ một viên nữa. Gọi $s_n$ là số viên đá trong mọi lối dài $n$ mét. Có $2^{n-2}$ mẹ, vì thế

$$s_n=2s_{n-1}+2^{n-2}.$$

| Mét | Số lối | Số viên trong mọi lối |
|---:|---:|---|
| 1 | 1 | 1 |
| 2 | 2 | $2\cdot1+1=3$ |
| 3 | 4 | $2\cdot3+2=8$ |
| 4 | 8 | $2\cdot8+4=20$ |
| 5 | 16 | $2\cdot20+8=48$ |

Ông thợ không ưa cái phần $2^{n-2}$. Mẹo hôm trước chỉ dùng được khi ngoài các số đứng trước ra không cộng thêm gì. Nhưng phần này mỗi lần lại gấp đôi, nên có cách làm cho mất đi. Lấy hai dòng của bốn mét và ba mét:

$$20=2\cdot8+4,\qquad 8=2\cdot3+2.$$

Nhân đôi dòng thứ hai, được $16=4\cdot3+4$, rồi đem dòng thứ nhất trừ đi dòng ấy. Số 4 biến mất, còn lại $20-16=2\cdot8-4\cdot3$, tức là $20=4\cdot8-4\cdot3$. Từ ba mét trở lên, ở chỗ nào cũng làm được như vậy, vì phần cộng thêm luôn gấp đôi phần của lần trước:

$$s_n=4s_{n-1}-4s_{n-2}.$$

Đó chính là quy tắc của ông thợ. Các lũy thừa của $r$ thỏa mãn quy tắc ấy nếu $r^2=4r-4$. Tức là $r^2-4r+4=0$, hay $(r-2)^2=0$, mà một bình phương chỉ bằng 0 khi chính số ấy bằng 0. Vậy chỉ có một nghiệm, là 2.

## Hai chiếc chìa khóa

Oliver chẳng lo. Hôm trước có hai nghiệm và hai hệ số. Hôm nay cũng có hai nghiệm, chỉ là cả hai đều bằng 2. Cậu bèn lấy $b$ phần của dãy thứ nhất và $c$ phần của dãy thứ hai:

$$b\cdot2^n+c\cdot2^n=(b+c)\cdot2^n.$$

Cậu nhìn vế phải một lúc lâu. Trong túi cậu có hai chiếc chìa khóa mở kho dụng cụ của bà ngoại. Chiếc thứ hai được giũa theo chiếc thứ nhất. Có một tối, chiếc thứ nhất không mở được cửa, thế là cậu thử chiếc thứ hai, và kết quả y như vậy. Khi ấy cậu cứ tưởng mình đen đủi.

Tách $b$ với $c$ thế nào thì rốt cuộc vẫn chỉ có một hệ số là $b+c$. Muốn trúng số đầu tiên thì $2(b+c)=1$, nên tổng ấy bằng $\frac12$, và số thứ hai thành $4\cdot\frac12=2$. Nhưng số thứ hai phải là 3.

![Hình 3. Trục ngang là số $x$, còn độ cao của đường cong là giá trị của biểu thức. Nghiệm là chỗ giá trị ấy bằng 0. Đường cong hôm trước ở bên trái có hai chỗ như thế, đường cong hôm nay ở bên phải chỉ có một.](figs/03-vi.svg)

::: {.verse}
**Hai chiếc chìa khóa**

| Chìa này tra mãi không vào,
| Lấy ngay chìa khác, thế nào cũng xong!
| Giũa theo y hệt, uổng công:
| Chìa kia cũng vậy, đứng trông cửa cài.
| Tưởng đâu có một thành hai,
| Hóa ra vẫn một, đứng ngoài tới khuya.
:::

## Dãy còn thiếu

Vậy là thiếu một dãy, mà chẳng ai biết tìm ở đâu. Alice nhìn lại những con số đang có. Nếu các lũy thừa của 2 chưa đủ thì ít ra cô cũng muốn biết là thiếu bao nhiêu. Cô đem mỗi số viên đá chia cho lũy thừa của 2 ở cùng chỗ.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $s_n$ | 1 | 3 | 8 | 20 | 48 | 112 |
| $2^n$ | 2 | 4 | 8 | 16 | 32 | 64 |
| $s_n:2^n$ | $\frac12$ | $\frac34$ | $1$ | $\frac54$ | $\frac32$ | $\frac74$ |

Nếu chỉ cần một dãy nhân với một hệ số thích hợp thì chỗ nào cũng phải ra cùng một số. Đằng này thương cứ tăng dần, mỗi lần đúng một phần tư. Cứ thế mãi. Hãy lấy dòng $s_n=2s_{n-1}+2^{n-2}$ và chia từng phần cho $2^n$:

$$\frac{s_n}{2^n}=\frac{2s_{n-1}}{2^n}+\frac{2^{n-2}}{2^n}=\frac{s_{n-1}}{2^{n-1}}+\frac14.$$

Vậy mỗi thương bằng thương đứng ngay trước cộng thêm một phần tư. Thương bắt đầu từ $\frac12$, tức là hai phần tư, và sau $n-1$ lần thêm một phần tư thì bằng $\frac{n+1}4$.

![Hình 4. Số viên đá chia cho lũy thừa của 2. Cứ thêm một mét thì thêm một phần tư.](figs/04-vi.svg)

$$s_n=\frac{n+1}4\cdot2^n=\tfrac14\cdot2^n+\tfrac14\cdot n\,2^n$$

Dãy thứ hai hiện ra ngay đó. Đó là $n\,2^n$, tức là 2, 8, 24, 64: ở mỗi chỗ, lấy lũy thừa của 2 nhân với số thứ tự của chỗ ấy. Riêng dãy này cũng thỏa mãn quy tắc, chẳng hạn $4\cdot8-4\cdot2=24$. Vì sao chỗ nào cũng đúng? Ở chỗ thứ $n$, phải kiểm tra đẳng thức

$$n\,2^n=4\,(n-1)\,2^{n-1}-4\,(n-2)\,2^{n-2}.$$

Ở đây $4\cdot2^{n-1}$ bằng $2\cdot2^n$, còn $4\cdot2^{n-2}$ bằng $2^n$. Chia hai vế cho $2^n$ thì chỉ còn phải xem $n$ có bằng $2(n-1)-(n-2)$ hay không. Vế phải là $2n-2-n+2$, và bằng đúng $n$, dù ở chỗ nào. Lấy một phần tư của mỗi dãy là vừa trúng 1 và 3.

Với khu vườn mười mét thì cần $\frac{11}4\cdot1024=2816$ viên đá.

## Dãy ấy trốn ở đâu

Oliver vẫn chưa chịu. Chữ $n$ ấy ở đâu chui ra?

Giáo sư Abel hỏi cậu: nếu hai chiếc chìa khóa không giống hệt nhau thì sao? Lấy một quy tắc có hai nghiệm là 2 và $2{,}1$. Dãy các lũy thừa của $2{,}1$ thỏa mãn quy tắc ấy, dãy các lũy thừa của 2 cũng vậy, nên hiệu của hai dãy cũng thỏa mãn. Hiệu này nhỏ. Hãy chia hiệu cho khoảng cách giữa hai nghiệm, tức là cho $0{,}1$. Ở chỗ thứ 2, ta được

$$\frac{2{,}1^2-2^2}{2{,}1-2}=2{,}1+2=4{,}1,$$

vì $(2{,}1-2)(2{,}1+2)=2{,}1^2-2^2$. Kết quả có hai số hạng, số hạng nào cũng gần bằng 2. Ở chỗ thứ 3, ta được $2{,}1^2+2{,}1\cdot2+2^2=12{,}61$, có ba số hạng, số hạng nào cũng gần bằng 4. Ở chỗ thứ $n$ thì có $n$ số hạng, số hạng nào cũng gần bằng $2^{n-1}$.

| $n$ | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| $(2{,}1^n-2^n):0{,}1$ | $1$ | $4{,}1$ | $12{,}61$ | $34{,}481$ |
| $n\cdot2^{n-1}$ | 1 | 4 | 12 | 32 |

Nghiệm thứ hai càng tiến sát số 2 thì dãy trên càng sát dãy dưới. Gấp đôi dãy dưới, ta được 2, 8, 24, 64. Đó là $n\,2^n$, chính là dãy Alice đã tìm ra, vì $2\cdot2^{n-1}=2^n$. Vậy chữ $n$ đếm số các số hạng.

Với quy tắc hôm trước thì chữ $n$ chẳng giúp được gì. Ở đó 2 cũng là nghiệm, nhưng chỉ là nghiệm đơn. Dãy 2, 8, 24 không thỏa mãn quy tắc $a_n=a_{n-1}+2a_{n-2}$, vì $8+2\cdot2$ bằng 12 chứ không phải 24.

## Đếm lại lần nữa

Ông thợ muốn chắc chắn rồi mới đặt mua 2816 viên. Họ bèn đếm lại theo cách khác. Trong một lối dài mười mét có chín vạch chia mét. Tại mỗi vạch, hoặc có mạch nối giữa hai viên đá, hoặc không có, và ở vạch nào cũng được chọn tùy ý. Vậy mỗi vạch có mạch trong đúng một nửa số lối. Trung bình mỗi lối có $\frac92$ mạch, và số viên đá hơn số mạch một đơn vị. Vậy trung bình mỗi lối có $5\frac12$ viên. Có $2^9=512$ lối, và $512\cdot5\frac12=2816$.

![Hình 5. Bốn lối dài ba mét. Tại mỗi vạch trong hai vạch ở giữa, có hai trong bốn lối có mạch.](figs/05-vi.svg)

Đến thứ bảy thì bãi cỏ kín đá. Bà khách đi xem hết 512 lối, tháo kính ra, rồi đặt mua sỏi.

## Con đường đã đi

![Hình 6. Từ một bà khách đến dãy thứ hai.](figs/06-vi.svg)

::: {.verse}
**Dãy số đi trốn**

| Một mình dãy cũ loay hoay,
| Số đầu đã trúng, số hai lệch rồi.
| Chia từng số một, bạn ơi,
| Phần tư thêm mãi, chẳng thôi, đều đều.
| Dãy hai đâu khó bao nhiêu:
| Lấy $n$ nhân dãy đã nêu là thành.
| Nhớ rằng nghiệm kép mới đành,
| Nghiệm đơn thì chớ loanh quanh nhân vào.
:::

Alice còn băn khoăn một điều. Trong quy tắc đầu tiên của hôm nay, mỗi lần đều có một phần được cộng thêm, và nhờ phần ấy cứ gấp đôi nên mới có mẹo làm cho mất đi. Nếu mỗi ngày lại thêm một thứ mới, mà thứ ấy không chịu biến đi, thì làm thế nào?

## Bí mật toán học

> Nếu đa thức đặc trưng của $a_n=p\,a_{n-1}+q\,a_{n-2}$, với $q\neq0$, chỉ có một nghiệm $r$ thì $x^2-p\,x-q=(x-r)^2$, và $r$ được gọi là **nghiệm kép**. Riêng các lũy thừa $r^n$ thì chưa đủ. Dãy thứ hai là $n\,r^n$, và mọi dãy theo đúng quy tắc đều có dạng
>
> $$a_n=b\,r^n+c\,n\,r^n=(b+c\,n)\,r^n.$$
>
> Hai số đầu của dãy quyết định $b$ và $c$. Với nghiệm đơn thì $n\,r^n$ không theo đúng quy tắc.
>
> Nếu cùng một nghiệm xuất hiện ba lần thì thêm dãy thứ ba là $n^2r^n$, và cứ thế. Gọi chung là **nghiệm bội**. Riêng phần cuối này ta tạm tin, chưa chứng minh.

Trong $(b+c\,n)\,r^n$, hệ số của lũy thừa không cố định. Cứ sang chỗ kế tiếp thì hệ số ấy thêm $c$. Với nghiệm kép thì $r^2=pr+q$ và $2r=p$, từ đó có thể thử lại dãy $n\,r^n$ như trong truyện.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mẹ và con | Thêm viên mới, hoặc viên cuối dài hơn | Tìm quy tắc mà không sót lối nào |
| Nghiệm kép | Hai chìa khóa, chìa này giũa theo chìa kia | Lời nhắc: chỉ có một hệ số |
| Chia cho lũy thừa | Cầu thang, mỗi bậc một phần tư | Thấy được mình còn thiếu gì |
| Dãy $n\,r^n$ | Hai nghiệm nhích lại gần nhau | Dãy thứ hai khi có nghiệm kép |
| Đếm theo hai cách | Mỗi vạch có mạch hoặc không | Để chắc chắn trước khi ký |

## Thử nghĩ xem

1. Một dãy bắt đầu với 3 và 18, có quy tắc $a_n=6a_{n-1}-9a_{n-2}$. Hãy tìm công thức và thử lại ở chỗ thứ ba.
2. Những dãy theo quy tắc $a_n=2a_{n-1}-a_{n-2}$ trông như thế nào? Hãy thử bắt đầu với 5, 8.
3. Quy tắc $a_n=6a_{n-1}-12a_{n-2}+8a_{n-3}$ ứng với $(x-2)^3$. Hãy thử dãy $n^2\,2^n$, tức là $2,16,72,256$, ở chỗ thứ tư. Công thức cho quy tắc này có mấy hệ số?

::: {.answers}
**Lời giải.** 1. Phương trình là $(r-3)^2=0$. Từ $3(b+c)=3$ và $9(b+2c)=18$ ta được $b=0$, $c=1$, nên $a_n=n\,3^n$. Số thứ ba là $3\cdot27=81$, còn quy tắc cho $108-27=81$. 2. Ở đây 1 là nghiệm kép, mà $1^n$ luôn bằng 1, nên $a_n=b+c\,n$. Đó là những dãy mà hai số liền nhau luôn cách nhau một khoảng như nhau. Bắt đầu với 5, 8 thì tiếp theo là 11, 14, 17, nên $a_n=2+3n$. 3. $6\cdot72-12\cdot16+8\cdot2=432-192+16=256$, khớp. Có ba dãy là $2^n$, $n\,2^n$ và $n^2\,2^n$, nên có ba hệ số, và cần ba số đầu.
:::

## Ghi chú lịch sử

**Nghiệm kép trong chiếc ô tô.** Ô tô đứng trên những chiếc lò xo. Qua một chỗ xóc, nếu chỉ có lò xo thì xe sẽ nhún lên nhún xuống rất lâu, vì thế người ta lắp thêm bộ giảm xóc để hãm bớt. Giảm xóc yếu quá thì xe vẫn nhún. Mạnh quá thì xe trở về rất chậm. Ở giữa có một mức mà xe trở về vị trí cân bằng nhanh nhất mà không nhún. Kỹ sư gọi đó là tắt dần tới hạn. Phương trình của chuyển động cũng có hai nghiệm như các quy tắc của chúng ta, và đúng ở mức ấy thì hai nghiệm bằng nhau.

*Nguồn: OpenStax, University Physics Volume 1, Mục 15.5, Damped Oscillations.*
