---
title: Đọc ngay trên dây
form: 2
quote: "Tôi đã đi tới kẹp số mười chín. Ngoài ấy ẩm lắm, con số cũng ướt sũng."
by: "Trích báo cáo của một đoàn thám hiểm quay về sớm"
---

Hôm thứ Ba, người lát đường hỏi xin tấm thẻ ở kẹp số $50$, và chẳng ai hăng hái đi lấy.

Ông lát lối đi bằng hai loại đá: viên ngắn dài một bước, viên dài dài hai bước. Trên sợi dây của ông, thẻ ở kẹp số $n$ cho biết có bao nhiêu cách lát một lối đi dài $n$ bước. Hai cách lát là một nếu có cùng những viên đá ấy theo cùng một thứ tự. Lối đi bốn bước có năm cách lát, nên kẹp số $4$ giữ số $5$.

![Hình 1. Mọi cách lát lối đi bốn bước. Thẻ ở kẹp số 4 trên dây của người lát đường ghi 5.](figs/01-vi.svg)

Nay có một ông khách đặt một lối đi dài $50$ bước và muốn được chọn trong tất cả các cách lát. Oliver xỏ ủng cao su, xách đèn đi dọc theo dây, rồi quay về từ kẹp số $19$. Thẻ ở đó ghi $6765$. Theo lời cậu báo lại, từ đấy trở đi hầu như chỉ có nước kênh.

Trong khi ấy cái nhãn của sợi dây vẫn treo bên cửa sổ, khô ráo và bé tí: $\dfrac1{1-x-x^2}$. Có thể đọc một tấm thẻ ở tít ngoài xa ngay từ cái nhãn, không phải đi đến đó không?

## Sợi dây tự viết nhãn cho mình

Giáo sư Abel cho rằng không nên bắt đầu từ sợi dây của người lát đường. Trên một sợi dây cao hơn có treo các con số của tháp đĩa trong Chương 6. Thẻ ở kẹp số $n$ cho biết tháp $n$ đĩa cần bao nhiêu lần chuyển. Dây này theo một quy tắc: mỗi thẻ gấp đôi thẻ đứng ngay trước, rồi cộng thêm $1$.

$$0,\quad 2\cdot0+1=1,\quad 2\cdot1+1=3,\quad 2\cdot3+1=7,\quad 2\cdot7+1=15.$$

Quy tắc tính mỗi số của một dãy từ những số đứng trước nó gọi là **hệ thức truy hồi**. Alice gọi sợi dây này là $T$ và treo dưới nó dây $2xT$: vẫn các thẻ ấy, đã gấp đôi, và chậm một kẹp. Rồi cô lấy dây trên trừ dây dưới. Quy tắc cho biết ngay còn lại những gì. Từ kẹp số $1$ trở đi, thẻ nào cũng bằng hai lần thẻ trước cộng $1$, nên ở đó còn đúng $1$. Ở kẹp số $0$ vẫn là $0$.

![Hình 2. Dây của tháp đĩa, dây gấp đôi treo chậm một kẹp, và hiệu của chúng. Từ kẹp số 1 trở đi chỉ còn toàn số 1.](figs/02-vi.svg)

Vậy $T-2xT=x+x^2+x^3+\cdots$. Vế phải là dây toàn số một dời đi một kẹp, tức là $\dfrac{x}{1-x}$. Vế trái là $(1-2x)\,T$. Ghép lại thì ra cái nhãn:

$$T=\frac{x}{(1-x)(1-2x)}.$$

Làm được như thế vì quy tắc ở kẹp nào cũng như nhau, nên chỉ một phép trừ là dùng được nó ở mọi kẹp cùng lúc.

## Hai thẻ trên một kẹp

Bây giờ Alice nhìn mẫu số của cái nhãn. Ở đó có hai ngoặc, và hôm trước Alice đã gặp cả hai. $\dfrac1{1-2x}$ là dây $1,2,4,8,\dots$, còn $\dfrac1{1-x}$ là dây toàn số một. Biết đâu dây của tháp đĩa là $A$ lần dây thứ nhất cộng $B$ lần dây thứ hai? Cộng như thế, ta gọi là **pha** hai dây.

Muốn tìm $A$ và $B$ thì chỉ cần hai kẹp. Ở kẹp số $0$, dây pha có $A+B$, và số này phải bằng $0$. Ở kẹp số $1$ nó có $2A+B$, và số này phải bằng $1$. Số sau lớn hơn số trước đúng $A$, vậy $A=1$ và $B=-1$. Hai kẹp đầu thế là khớp, nhưng các kẹp khác thì chưa nói lên điều gì. Cho nên cô cộng hai phân số như ở trường, bằng cách quy đồng mẫu số:

$$\frac1{1-2x}-\frac1{1-x}=\frac{(1-x)-(1-2x)}{(1-2x)(1-x)}=\frac{x}{(1-2x)(1-x)}.$$

Cùng một nhãn thì cùng một dây, ở mọi kẹp. Mà thẻ của dây pha thì kẹp nào ta cũng biết:

$$T_n=2^n-1.$$

Với $n=4$ thì được $16-1=15$, đúng như trên. Với $50$ đĩa thì được $2^{50}-1$, và không ai phải nhấc một chiếc đĩa nào. Viết một phân số thành tổng của những phân số mà mỗi mẫu chỉ có một ngoặc gọi là tách thành **phân thức đơn giản**.

::: {.verse}
**Hai thẻ một kẹp**

| Mỗi kẹp treo hai thẻ,
| Cứ trừ nhau từng đôi:
| Một trừ một là hết,
| Hai trừ một, một thôi.
|
| Bốn trừ một còn ba,
| Tám trừ một còn bảy.
| Đúng số của tháp mà!
| Kẹp nào cũng như vậy.
|
| Người lát đường gãi cằm,
| Ngó sợi dây trước mặt:
| Tưởng là một, hóa ra
| Hai dây quen buộc chặt.
:::

## Hai ngoặc của người lát đường

Người lát đường cũng muốn dây của mình được tách ra như thế. Nhưng mẫu số trên nhãn của ông không có ngoặc nào. Ở đó chỉ có $1-x-x^2$, nên trước hết phải tìm ra các ngoặc. Ta tìm hai số $g$ và $h$ sao cho $(1-gx)(1-hx)=1-x-x^2$. Nhân ra thì ở kẹp số $1$ có $-(g+h)$, ở kẹp số $2$ có $gh$. Vậy ta cần

$$g+h=1,\qquad g\cdot h=-1.$$

Oliver thử các số nguyên, chẳng thấy cặp nào hợp, và định bỏ cuộc. Nhưng có ai bảo phải là số nguyên đâu. Thay $h=1-g$ vào đẳng thức thứ hai: $g(1-g)=-1$, tức là $g^2=g+1$. Đó là phương trình đặc trưng của Chương 6. Ở đó ta tìm số $t$ sao cho các lũy thừa $1,t,t^2,\dots$ tuân theo quy tắc của người lát đường. Phương trình có hai nghiệm

$$g=\frac{1+\sqrt5}2\approx1{,}618,\qquad h=\frac{1-\sqrt5}2\approx-0{,}618.$$

Chương 6 viết $t^2-t-1$, còn trên nhãn là $1-x-x^2$. Vẫn là các số $1,-1,-1$ ấy, xếp theo thứ tự ngược lại. Muốn từ bên này sang bên kia, ta chia $t^2-t-1=(t-g)(t-h)$ cho $t^2$ rồi viết $x$ thay cho $\frac1t$. Mỗi ngoặc được chia cho một $t$, nên $t-g$ thành $1-gx$.

![Hình 3. Đa thức của Chương 6 và mẫu số trên nhãn có cùng những con số, xếp ngược thứ tự.](figs/03-vi.svg)

## Hai dây không có số nguyên nào

Lại chỉ cần hai kẹp để biết cách pha. Ở kẹp số $0$ ta cần $A+B=1$, ở kẹp số $1$ ta cần $gA+hB=1$. Thay $B=1-A$ vào đẳng thức sau: $(g-h)A=1-h$. Mà $g-h=\sqrt5$ và $1-h=g$, vậy $A=\dfrac g{\sqrt5}\approx0{,}724$. Từ đó $B=1-A=\dfrac{-h}{\sqrt5}\approx0{,}276$.

Thế là khớp ở hai kẹp. Để biết chắc về các kẹp khác, Alice cộng hai phân số như đã làm với tháp đĩa:

$$\frac A{1-gx}+\frac B{1-hx}=\frac{(A+B)-(Ah+Bg)x}{(1-gx)(1-hx)}.$$

Ở đây $A+B=1$ và $Ah+Bg=\frac{gh-hg}{\sqrt5}=0$. Vậy tử là $1$, mẫu là $1-x-x^2$, đúng cái nhãn của người lát đường. Thẻ ở kẹp số $n$ trên dây của ông là $Ag^n+Bh^n$, tức là

$$\frac{g^{\,n+1}-h^{\,n+1}}{\sqrt5}.$$

| Kẹp | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Dây thứ nhất, $Ag^n$ | 0,724 | 1,171 | 1,894 | 3,065 | 4,960 | 8,025 |
| Dây thứ hai, $Bh^n$ | 0,276 | −0,171 | 0,106 | −0,065 | 0,040 | −0,025 |
| Cộng lại | 1 | 1 | 2 | 3 | 5 | 8 |

Trên cả hai dây không có lấy một số nguyên, vậy mà ở kẹp nào tổng cũng là số nguyên, vì hai bên cùng một nhãn. Dây thứ hai cứ qua mỗi kẹp lại nhỏ dần, vì giá trị tuyệt đối của $h$ nhỏ hơn $1$. Nó bắt đầu từ $0{,}276$ nên không bao giờ lớn tới một nửa. Vậy **thẻ ở kẹp số $n$ là số nguyên gần $Ag^n$ nhất**.

![Hình 4. Dây của người lát đường là tổng của hai dây. Dây thứ nhất cứ mỗi kẹp lại tăng 1,618 lần, dây thứ hai đổi dấu luân phiên, tắt dần, và được vẽ cao gấp 20 lần.](figs/04-vi.svg)

Ở kẹp số $10$, cách này cho $88{,}998$, vậy thẻ ghi $89$. Ở kẹp số $50$, Oliver hỏi chiếc máy tính bỏ túi, và nó trả lời $20\,365\,011\,074$. Người lát đường phải ngồi xuống. Ông bảo nếu mỗi giây xem một cách lát thì ông khách sẽ ngồi chọn hơn sáu trăm năm.

## Một ngoặc lặp hai lần

Với tháp đĩa và với người lát đường, mẫu số có hai ngoặc khác nhau. Nếu hai ngoặc giống hệt nhau thì sao?

Người lát đường có sẵn một dây mẫu cho chuyện này. Ông xếp $n$ viên đá thành một hàng, mỗi viên màu đỏ hoặc màu xanh, rồi đặt một cái cổng vào trước, vào sau, hoặc vào giữa hai viên nào đó. Có $2^n$ cách chọn màu và $n+1$ chỗ đặt cổng, vậy các thẻ là $(n+1)2^n$: $1,4,12,32$ và cứ thế tiếp. Trước cổng là một hàng đá màu, sau cổng là một hàng nữa, và hai độ dài cộng lại bằng $n$. Vậy dây này là một tích,

$$\frac1{1-2x}\cdot\frac1{1-2x}=\frac1{(1-2x)^2}.$$

![Hình 5. Hai viên đá, đỏ hoặc xanh, và một cái cổng: 3 chỗ đặt cổng nhân 4 cách tô màu là 12 hàng.](figs/05-vi.svg)

Oliver pha như lúc nãy: $A$ lần $\frac1{1-2x}$ và $B$ lần $\frac1{1-2x}$. Nhưng thế thì cũng chỉ là $(A+B)$ lần của một dây duy nhất. Nếu ở kẹp số $0$ nó có $1$ thì ở kẹp số $1$ nó có $2$, chứ không có $4$. Ngoặc lặp hai lần cần thêm một dây nữa, chính là dây $\frac1{(1-2x)^2}$. Các thẻ của dây ấy có được từ $1+2x+3x^2+\cdots=\frac1{(1-x)^2}$ khi đặt $2x$ vào chỗ của $x$. Thế là đủ: tử của $\frac A{1-cx}+\frac B{(1-cx)^2}$ là $(A+B)-Acx$, và với $c\ne0$ thì đó có thể là bất kỳ tử nào chỉ dùng đến kẹp số $0$ và kẹp số $1$. Vậy **ngoặc $1-cx$ lặp hai lần thì trong phép pha có cả thẻ $c^n$ lẫn thẻ $(n+1)c^n$**.

## Quy tắc có đuôi

Trên gác phơi, bà thợ giặt treo áo thành hàng, áo trắng, áo xanh hoặc áo vàng, và bà muốn hàng nào cũng có ít nhất một chiếc áo vàng. Gọi $a_n$ là số hàng như thế có $n+1$ chiếc áo. Nếu chiếc cuối màu vàng thì $n$ chiếc kia tùy ý, được $3^n$ hàng. Nếu chiếc cuối màu trắng hoặc xanh thì áo vàng phải nằm trong số những chiếc kia, được $2a_{n-1}$ hàng:

$$a_n=2a_{n-1}+3^n,\qquad a_0=1.$$

Các thẻ là $1$, $2\cdot1+3=5$, $2\cdot5+9=19$, $2\cdot19+27=65$. Alice trừ đi dây gấp đôi, và còn lại đúng cái đuôi $1,3,9,27,\dots$ với nhãn $\frac1{1-3x}$. Vậy dây của các hàng áo này có nhãn $\frac1{(1-2x)(1-3x)}$, cái đuôi chỉ mang thêm một ngoặc vào mẫu. Pha ra thì được $3\cdot3^n-2\cdot2^n=3^{n+1}-2^{n+1}$. Không cần dây cũng thử lại được: trong tất cả $3^{n+1}$ hàng, bỏ đi $2^{n+1}$ hàng không có áo vàng.

![Hình 6. Chín hàng hai chiếc áo. Bốn hàng không có áo vàng, năm hàng có ít nhất một chiếc.](figs/06-vi.svg)

Lần nào cũng làm từng ấy việc.

| Việc | Cách làm | Với tháp đĩa |
|---|---|---|
| 1 | Trừ đi các bản sao đã dời, theo đúng quy tắc | $T-2xT=x+x^2+\cdots$ |
| 2 | Viết cái nhãn | $\dfrac{x}{(1-x)(1-2x)}$ |
| 3 | Tách nhãn theo các ngoặc | $\dfrac1{1-2x}-\dfrac1{1-x}$ |
| 4 | Đọc thẻ ở kẹp số $n$ | $2^n-1$ |

Cách này dùng được khi mỗi thẻ tính từ một số thẻ cố định đứng trước, lúc nào cũng nhân với những số ấy, và cái đuôi, nếu có, cũng mang một nhãn như thế. Với quy tắc $a_n=n\cdot a_{n-1}$ và các thẻ $1,1,2,6,24$ thì không dùng được. Ở đó mỗi kẹp nhân với một số khác, nên không có bản sao nào trừ được mọi kẹp cùng một lúc.

## Con đường đã đi

![Hình 7. Từ một quy tắc đến một tấm thẻ ở tít ngoài xa.](figs/07-vi.svg)

Ông khách rốt cuộc chọn lối đi toàn đá ngắn, năm mươi viên thẳng một hàng, vì đó là cách đầu tiên người ta đưa ông xem. Alice để lại mấy dòng cho đoàn thám hiểm sau:

::: {.verse}
**Đọc kẹp năm mươi**

| Đem dây trừ bản sao đi,
| Đầu dây vài thẻ, còn gì nữa đâu.
| Thẻ còn thì viết lên đầu,
| Dưới ghi cách đã trừ nhau lúc này.
| Rồi đem tách mẫu ra ngay,
| Ngoặc nào cũng có một dây quen rồi.
| Năm mươi, kẹp ấy xa xôi,
| Đọc bên cửa sổ, ủng thôi khỏi cần.
:::

Trong những quy tắc hôm nay, mỗi thẻ chỉ tính từ một hai thẻ đứng ngay trước. Nhưng trên gác phơi, bà thợ giặt đang lồng áo vào trong áo cho đỡ chật, và ở đó, quy tắc của mỗi tấm thẻ đòi đến tất cả những thẻ đứng trước, nhân với nhau từng cặp. Một sợi dây như thế liệu có nhãn không?

## Bí mật toán học

> **Hệ thức truy hồi tuyến tính:** $a_n=c_1a_{n-1}+c_2a_{n-2}+\cdots+c_ka_{n-k}$ với mọi $n\ge k$, trong đó $c_1,\dots,c_k$ là các số cố định.
>
> **Hàm sinh của dãy là một phân thức:** $\displaystyle\sum_{n\ge0}a_nx^n=\frac{P(x)}{1-c_1x-c_2x^2-\cdots-c_kx^k}$, trong đó $P$ dừng trước kẹp số $k$. Với $k=2$ thì $P=p_0+p_1x$. Tử $P$ do $k$ số đầu tiên $a_0,\dots,a_{k-1}$ quyết định. Ngược lại, mỗi phân thức như vậy cho một dãy số thỏa mãn hệ thức truy hồi này.
>
> **Phân thức đơn giản:** nếu mẫu là $(1-r_1x)\cdots(1-r_kx)$ với các số $r_1,\dots,r_k$ khác nhau thì $a_n=A_1r_1^n+\cdots+A_kr_k^n$. Nếu ngoặc $1-rx$ lặp hai lần thì phần của nó là $(A+Bn)\,r^n$. Nếu lặp $m$ lần thì ngoặc đứng trước $r^n$ có đến $n^{m-1}$.
>
> **Số Fibonacci:** các hệ số của $\dfrac1{1-x-x^2}$ là $\dfrac{g^{n+1}-h^{n+1}}{\sqrt5}$ với $g=\dfrac{1+\sqrt5}2$ và $h=\dfrac{1-\sqrt5}2$.

Đọc ký hiệu lớn $\sum_{n\ge0}$ là "các thẻ ở mọi kẹp từ $0$ trở đi, buộc lại với nhau". Mẫu của phân thức là đa thức đặc trưng của Chương 6 viết ngược lại, và các số $r_i$ là nghiệm của đa thức ấy. Mẫu như vậy lúc nào cũng tách được thành các ngoặc, nếu cho phép dùng số phức. Đó là một định lý của đại số mà ở đây ta tạm tin. Nếu hệ thức có thêm một số hạng như $1$ hay $3^n$ thì số hạng ấy đem thêm ngoặc của nó vào mẫu. Số $g$ là tỉ số vàng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Từ quy tắc đến nhãn | Dây trừ đi bản sao đã gấp đôi | Biến quy tắc dài vô tận thành một phân số |
| Phân thức đơn giản | Hai thẻ trên mỗi kẹp | Đọc một tấm thẻ ở xa |
| Hai kẹp là đủ | $A+B$ và $2A+B$ | Tìm cách pha |
| Mẫu số và đa thức đặc trưng | Cùng các con số, đọc ngược lại | Nối Chương 6 với sợi dây này |
| Ngoặc lặp hai lần | Cái cổng trong hàng đá màu | Hiểu thừa số $n+1$ |
| Số hạng phụ | Ít nhất một chiếc áo vàng | Giải những quy tắc có đuôi |

## Thử nghĩ xem

1. Một dây bắt đầu bằng $2$ và $5$, sau đó mỗi thẻ bằng $5$ lần thẻ ngay trước trừ $6$ lần thẻ trước nữa. Hãy chỉ ra rằng nhãn của dây là $\dfrac{2-5x}{(1-2x)(1-3x)}$, rồi tìm thẻ ở kẹp số $n$.
2. Vì sao với dây $\dfrac{1}{1-x-x^2}$ ta không cần đến ủng cao su, dù $g$ có vô số chữ số thập phân?
3. Oliver thấy các thẻ $1,2,4,8,16$ ở năm kẹp và bảo dây này chắc chắn là $\dfrac1{1-2x}$. Cậu nói có đúng không?

::: {.answers}
**Lời giải.** 1. Nhân dây với $1-5x+6x^2=(1-2x)(1-3x)$. Ở kẹp số $0$ có $2$, ở kẹp số $1$ có $5-5\cdot2=-5$, và theo quy tắc thì mọi kẹp sau đều có $0$. Khi pha thì $A+B=2$ và $2A+3B=5$, vậy $A=B=1$. Thẻ là $2^n+3^n$: $2,5,13,35$. 2. Thẻ là số nguyên gần $Ag^n$ nhất. Chỉ cần đủ nhiều chữ số thập phân của $g$ là biết đó là số nào, và với kẹp số $50$ thì một chiếc máy tính có chừng mười lăm chữ số là đủ. 3. Chỉ có năm thẻ thì chưa thể nói thế. Nhiều dây bắt đầu như vậy rồi sau đó rẽ khác nhau. Cậu cần một quy tắc đúng ở mọi kẹp, hoặc một cái nhãn.
:::

## Ghi chú lịch sử

**Một công thức mang tên người khác.** Công thức tính số Fibonacci có $\sqrt5$ thường được gọi là công thức Binet. Jacques Binet công bố nó năm 1843. Trang tiểu sử của ông trong kho tư liệu MacTutor cho biết ông không phải người đầu tiên tìm ra, vì Abraham de Moivre đã phát hiện công thức này từ năm 1718. Cũng trang ấy kể rằng Binet được nhớ đến nhiều hơn nhờ các nghiên cứu về ma trận và quy tắc nhân hai ma trận. Ma trận cũng đưa được người lát đường từ con số này sang con số kế tiếp.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jacques Philippe Marie Binet", MacTutor History of Mathematics.*
