---
title: Những ngôi nhà bên trái đường
form: 2
quote: "Bên trái cứ ba mốc thì có một mốc của tôi. Thế mà chưa ai mời tôi sang chơi bao giờ."
by: "Nhà 3, bên phải đường"
---

Nếu một bên đường hết nhà thì bà Tullakarr khỏi phải vác thang băng qua đường nữa, và bà sẽ chẳng than phiền gì. Người than phiền sẽ là Oliver, nếu đó là bên trái. Cậu thuận tay trái, và cậu vừa lập ra Hội Nhà Bên Trái. Tối hôm ấy cậu đi mời hội viên, mang theo một chồng thiệp và nguyên một chiếc bánh.

Bên trái là các mốc chia cho 4 dư 1: 5, 9, 13, 17, 21, ... Bên phải là các mốc chia cho 4 dư 3: 3, 7, 11, 15, 19, ... (Các mốc chẵn nằm giữa lối đi, và chỉ mốc 2 có nhà.) Ở mốc 9 chẳng có ai. Oliver cho là người ta đi nghỉ. Rồi cậu đến mốc 21.

::: {.verse}
**Hội Nhà Bên Trái**

| Thiệp mời viết sẵn một chồng:
| "Hội nhà bên trái, mời ông mời bà."
| Nhà năm nhận thiệp cười xòa,
| Mười ba, mười bảy bước ra vẫy chào.
|
| Hai mươi mốt, gõ thế nào,
| Gõ xiêu cột mốc, lẽ nào vắng nhà?
| Bên kia số bảy, số ba
| Cùng sang nhận bánh: "Đây là mốc chung."
:::

![Hình 1. Hai bên đường. Mốc 21 nằm bên trái, còn hai chủ của mốc ấy ở bên phải.](figs/01-vi.svg)

## Mốc bên trái là của ai

Mốc 21 là $3\cdot7$, nên thuộc về nhà 3 và nhà 7. Cả hai đều ở bên phải. Hai nhà bên phải làm sao lại có chung một mốc bên trái? Số bên phải là bội của 4 bớt đi 1. Nhân hai số như thế thì hai dấu trừ gặp nhau, mà $(-1)\cdot(-1)=1$:

$$(4a-1)(4b-1)=4(4ab-a-b)+1.$$

Vậy tích đứng bên trái. Bảng này giống hệt bảng nhân dấu cộng, dấu trừ:

| nhân | trái | phải |
|---|---|---|
| **trái** | trái | phải |
| **phải** | phải | trái |

Riêng với bên phải, chỉ cái bảng nhỏ này là đủ. Ta bắt đầu từ đó.

## Bên phải không bao giờ hết

Giả sử có người bảo bên phải chỉ có các nhà 3, 7 và 11. Ta nhân các số ấy với nhau, lấy bốn lần tích rồi bớt 1:

$$4\cdot3\cdot7\cdot11-1=923=13\cdot71.$$

Số 923 là bội của 4 bớt đi 1, nên đứng bên phải. Có thể nào mọi thừa số nguyên tố của 923 đều ở bên trái không? Không, vì trái nhân trái vẫn là trái. Phải có ít nhất một thừa số ở bên phải. Ở đây là 71. Số này không thể nằm trong danh sách ấy, vì 3, 7 và 11 là ước của số kế tiếp, 924, nên không thể là ước của 923. Vậy danh sách còn thiếu, và danh sách hữu hạn nào khác cũng thế. Đây là chứng minh ngày xưa của Euclid, sửa đi một chút.

Oliver muốn làm ngay như thế cho bên trái. Bốn lần tích, cộng 1! Danh sách đầu tiên của cậu mới có số 5, và $4\cdot5+1$ là 21.

Thế là cậu lại đứng trước cái mốc có hai người chủ ở bên kia đường. Số bên trái không nhất thiết có thừa số nguyên tố bên trái, vì hai số bên phải cũng làm được.

## Những con số kén khách

Vậy với bên trái, ta cần những con số khéo hơn, những số mà không nhà nào bên phải là ước. Alice thử lấy bình phương của số chẵn rồi cộng 1:

| $a$ | $a^2+1$ | Các thừa số nguyên tố |
|---:|---:|---|
| 2 | 5 | 5 |
| 4 | 17 | 17 |
| 8 | 65 | 5 và 13 |
| 12 | 145 | 5 và 29 |
| 18 | 325 | 5, 5 và 13 |

Không có 3, không có 7, cũng không có 11. Tất cả các số nguyên tố này đều ở bên trái. Có phải may mắn không?

Ta hỏi một vũ công. (Ở Chương 2 có cả một trường múa.) Cô đeo số $a$ và nhảy trên một mặt số tròn có $p$ vạch. Cô xuất phát ở vạch 1, và mỗi bước là lấy số của vạch đang đứng nhân với $a$. Chỉ tính số dư khi chia cho $p$. Số bước cho đến khi cô về lại vạch 1 lần đầu tiên gọi là cấp của $a$ modulo $p$.

Giờ lấy một số nguyên tố lẻ $p$ là ước của $a^2+1$. Khi đó $a^2$ là bội của $p$ bớt đi 1, tức là $a^2\equiv-1\pmod p$. Vậy sau hai bước, vũ công đứng ở vạch cuối cùng, vạch $p-1$, cũng có thể gọi là $-1$. Đó không phải vạch 1, vì $p$ khác 2. Sau bốn bước, cô đứng ở $(-1)\cdot(-1)=1$. Cô có thể về vạch 1 sớm hơn không? Nếu một bước đã trọn vòng thì sau hai bước cô cũng phải ở vạch 1. Nếu ba bước trọn vòng thì bước thứ tư đi từ 1 đến 1, tức là một bước đã trọn vòng. Vậy vòng của cô có đúng bốn bước.

![Hình 2. Vũ công trên mặt số có 13 vạch, với a = 5, vì 13 là ước của 5² + 1 = 26. Sau hai bước cô ở vạch 12, tức là −1, và sau bốn bước thì về vạch 1.](figs/02-vi.svg)

Trên mặt số có 13 vạch, cô ở vạch 1 sau 4, 8 và 12 bước, mà 12 là $13-1$. Định lý nhỏ Fermat nói rằng lúc nào cũng thế: sau $p-1$ bước thì vũ công nào cũng ở vạch 1, đeo số nào cũng vậy, miễn là số ấy không chia hết cho $p$. Mỗi vòng của cô có bốn bước, nên $p-1$ phải là bội của 4. Nghĩa là $p$ chia cho 4 dư 1. Một nhà chỉ có thể là ước của $a^2+1$ khi ở bên trái đường (hoặc là nhà 2).

Phần còn lại vẫn là Euclid. Lấy các nhà bên trái trong một danh sách, nhân với nhau, gấp đôi tích lên, bình phương, rồi cộng 1. Từ 5 và 13 ta được $130^2+1=16\,901$. Mọi thừa số nguyên tố của một số như thế đều ở bên trái, và không thừa số nào có trong danh sách. Vậy bên trái cũng không bao giờ hết, và bà Tullakarr vẫn phải băng qua đường.

## Phần mới

Có vô số nhà chia cho 5 dư 1 không? Chia cho 12 thì sao? Muốn biết, ta cần những con số chỉ cho lọt các vũ công có vòng 5 bước, hay vòng 12 bước.

$a^2+1$ từ đâu mà ra? Hãy cho vũ công đeo số 10. Trên mặt số nào thì sau bốn bước cô về lại vạch 1? Trên những mặt số mà $p$ là ước của $10^4-1$. Ta phân tích số này:

$$10^4-1=9999=9\cdot11\cdot101.$$

Số 9 là $10-1$. Trên mặt số có 3 vạch, cô không hề rời vạch 1, nên một bước đã là trọn vòng. Tích $9\cdot11$ là $99=10^2-1$. Trên mặt số có 11 vạch, vòng của cô có hai bước. Chỉ số 101 là mới. Trên mặt số có 101 vạch, cô đi từ 1 đến 10, đến 100, đến 91 rồi về 1, vừa đúng bốn bước. Mà 101 chính là $10^2+1$.

Thay số 4 bằng số khác cũng thế. Ta lấy $10^n-1$ rồi bỏ đi mọi phần đã gặp ở những ước nhỏ hơn của $n$. Còn lại là **phần mới**. Với số 6, các ước 1, 2 và 3 đã cho các phần 9, 11 và 111. Vì $999\,999=9\cdot11\cdot111\cdot91$ nên 91 là phần mới.

![Hình 3. Các số 10ⁿ − 1 viết thành tích. Phần màu cam ở cuối mỗi hàng là phần mới. Các phần khác đều đã có ở một hàng phía trên.](figs/03-vi.svg)

Viết chữ $x$ thay cho số 10, ta được các công thức. Công thức cho số 4 là

$$x^4-1=(x-1)(x+1)(x^2+1).$$

Phần mới ứng với $n$ viết là $\Phi_n(x)$, với chữ Hy Lạp Phi. Đây là năm phần mới, cùng giá trị tại 10:

| $n$ | Phần mới $\Phi_n(x)$ | Giá trị tại 10 | Các thừa số nguyên tố |
|---:|---|---:|---|
| 3 | $x^2+x+1$ | 111 | 3 và 37 |
| 4 | $x^2+1$ | 101 | 101 |
| 5 | $x^4+x^3+x^2+x+1$ | 11 111 | 41 và 271 |
| 6 | $x^2-x+1$ | 91 | 7 và 13 |
| 12 | $x^4-x^2+1$ | 9901 | 9901 |

37 chia cho 3 dư 1. 41 và 271 chia cho 5 dư 1, 7 và 13 chia cho 6 dư 1, 9901 chia cho 12 dư 1. Chỉ có số 3 ở dòng đầu là không khớp. Nhưng 3 là ước của $n=3$. Chỉ có ước của $n$ mới lách vào được như thế. Với mọi thừa số nguyên tố $p$ khác của $\Phi_n(a)$, vũ công cần đúng $n$ bước (lý do nằm ở phần sau cái khung), nên $p-1$ là bội của $n$, hệt như với số 4.

Có điều đó rồi thì chứng minh của Euclid chạy được với mọi $n$: có vô số số nguyên tố chia cho $n$ dư 1.

## Bốn cánh cửa

Còn những nhà có số dư khác? Hãy xếp các nhà theo chữ số cuối, ta được mười cánh cửa. Sau cửa 5 chỉ có nhà 5, sau cửa 2 chỉ có nhà 2, còn sau các cửa 0, 4, 6 và 8 chẳng có ai. Mọi số tận cùng là 5 đều có ước chung 5 với 10. Có ước chung như thế thì cửa cùng lắm chỉ để lọt một nhà.

![Hình 4. Các nhà dưới 1000, xếp theo chữ số cuối. Cửa 2 và cửa 5 mỗi cửa có một nhà.](figs/04-vi.svg)

Bốn cửa kia thì mở: 1, 3, 7 và 9. Với cửa 1 ta có phần mới $\Phi_{10}$. Với vài cửa khác, người ta đã tìm ra mẹo riêng, nhưng không có mẹo nào dùng được cho mọi cửa. Dù vậy, cửa nào cũng đúng: nếu $a$ và $n$ nguyên tố cùng nhau, tức là không có ước chung nào ngoài 1, thì có vô số số nguyên tố chia cho $n$ dư $a$. Gustav Lejeune Dirichlet chứng minh điều đó năm 1837. Ông cho mỗi cửa một cái bát riêng, như cái bát trên xe của bà Tullakarr, rồi chỉ ra rằng không bát nào có mức chặn trên. Muốn biết ông làm thế nào để dầu của các bát khỏi lẫn vào nhau thì cần nhiều dụng cụ hơn ta đang có. Vì vậy định lý này ta tạm tin lời ông.

Năm 1896 người ta còn chứng minh rằng về lâu về dài các cửa mở được chia phần bằng nhau. Với chữ số cuối, mỗi cửa một phần tư. Với hai bên đường, mỗi bên một nửa.

## Cuộc đua

Về lâu về dài phần của hai bên bằng nhau, nhưng bên này vẫn có thể hơn bên kia vài nhà. Bà Tullakarr có ghi sổ:

| Đến mốc | Bên phải | Bên trái |
|---:|---:|---:|
| 100 | 13 | 11 |
| 1000 | 87 | 80 |
| 10 000 | 619 | 609 |
| 100 000 | 4808 | 4783 |
| 1 000 000 | 39 322 | 39 175 |

Dòng nào bên phải cũng dẫn trước. Oliver cứ đi tiếp, và đến nhà 26 861, lần đầu tiên bên trái hơn được một nhà. Cậu reo lên. Nhà ngay sau đó là 26 863, ở bên phải, thế là lại hòa. Lần dẫn trước tiếp theo là ở nhà 616 841.

![Hình 5. Bên phải hơn bên trái bao nhiêu nhà, tính đến mốc 30 000. Qua mấy trăm mốc đầu, đến tận gần 26 861 đường này mới trở về số 0.](figs/05-vi.svg)

Chuyện này không trái với việc chia phần bằng nhau. Đến một triệu, bên phải hơn 147 nhà, trong số hơn 78 000 nhà. Tính ra chỉ chừng hai phần nghìn.

## Con đường đã đi

![Hình 6. Từ cái mốc có hai người chủ ở bên kia đường đến mọi cánh cửa mở.](figs/06-vi.svg)

Trong buổi họp đầu tiên của hội, Alice đọc biên bản:

::: {.verse}
**Biên bản cuộc họp**

| Phải nhân phải ra trái,
| Trái nhân trái vẫn nguyên.
| Bốn lần tích, bớt một:
| Bên phải có nhà liền.
|
| Muốn tìm nhà bên trái,
| Thêm một vào bình phương.
| Vũ công nhảy bốn bước
| Là trọn một vòng đường.
|
| Cửa nào ước chung khóa
| Thì một nhà là cùng.
| Các cửa kia cứ mở,
| Nhà nối nhà trập trùng.
|
| Chứng minh dài lắm đấy,
| Dirichlet đã lo.
| Tối nay tin cái đã,
| Khuya rồi, mèo ngáy to.
:::

"Khoảng một nửa số nhà là của hội ta," Oliver nói, và cậu lấy làm mãn nguyện. Đến bữa tiệc lớn của hội, cậu gửi thiệp cho cả nửa bên kia, vì lần trước họ đã sang nhận bánh. Trên thiệp ghi: "Mời đến vào khoảng bảy giờ." Bà Tullakarr lật tấm thiệp của mình hết mặt này sang mặt kia. Khi nói "khoảng" thì đúng ra người ta hứa điều gì?

## Bí mật toán học

> **Phần mới:** $\displaystyle x^n-1=\prod_{d\mid n}\Phi_d(x)$. $\Phi_n$ gọi là đa thức chia đường tròn thứ $n$.
>
> **Các thừa số nguyên tố:** nếu số nguyên tố $p$ là ước của $\Phi_n(a)$ mà không là ước của $n$ thì $a$ có cấp $n$ modulo $p$, và $p\equiv1\pmod n$.
>
> **Suy ra:** với mỗi $n\ge1$ có vô số số nguyên tố $p\equiv1\pmod n$.
>
> **Định lý Dirichlet (ở đây không chứng minh):** nếu ƯCLN$(a,n)=1$ thì có vô số số nguyên tố $p\equiv a\pmod n$.

Cách đọc các ký hiệu: $p\equiv a\pmod n$ nghĩa là $p$ và $a$ đồng dư modulo $n$, tức là có cùng số dư khi chia cho $n$. Gọi là "chia đường tròn" vì trong các số phức, $n$ nghiệm của $x^n=1$ chia một đường tròn thành những phần bằng nhau, như các giờ trên mặt đồng hồ. Định nghĩa chính xác: $\Phi_n(x)$ là tích của mọi $x-\zeta$, trong đó $\zeta$ cần đúng $n$ bước mới về lại 1. Mọi hệ số của $\Phi_n$ đều là số nguyên. Đến $n=104$ chỉ có các hệ số $0$, $1$ và $-1$, còn ở $n=105$ thì xuất hiện $-2$.

Vì sao vũ công không về vạch 1 sớm hơn? Nếu cô về sau $d<n$ bước thì modulo $p$, số $a$ vừa là nghiệm của một phần cũ, vừa là nghiệm của phần mới. Khi đó $a$ là nghiệm kép của $x^n-1$. Tại nghiệm kép thì đạo hàm $nx^{n-1}$ cũng bằng 0. Nhưng $p$ không là ước của $n$, cũng không là ước của $a$. Để có danh sách vô tận, ta thay $x$ bằng một bội đủ lớn của $n\,p_1p_2\cdots p_r$. Giá trị của $\Phi_n$ khi ấy đồng dư với $1$ hoặc $-1$ modulo $n$ và modulo mỗi số nguyên tố trong danh sách, vì hệ số tự do của $\Phi_n$ là $1$ hoặc $-1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $4N-1$ | Trái nhân trái vẫn là trái | Tìm một nhà mới bên phải |
| $a^2+1$ | Vũ công có vòng bốn bước | Tìm một nhà mới bên trái |
| Phần mới $\Phi_n$ | Phần cuối hàng, chưa hàng nào ở trên có | Tìm số nguyên tố chia cho $n$ dư 1 |
| Định lý Dirichlet | Cửa mở, trừ khi có ước chung khóa lại | Biết cấp số cộng nào chứa vô số số nguyên tố |
| Chia phần bằng nhau | Cuộc đua hơn nhau vài nhà | Phân biệt tỉ lệ với số lượng |

## Thử nghĩ xem

1. Vì sao $6N-1$ cho ta số nguyên tố mới chia cho 6 dư 5, mà $6N+1$ lại không làm được như thế với số dư 1? Hãy nhìn số 25.
2. $\Phi_6(5)=21=3\cdot7$. Số 3 chia cho 6 không dư 1. Quy tắc có sai không?
3. Có bao nhiêu nhà chia cho 9 dư 6?

::: {.answers}
**Lời giải.** 1. Trừ 2 và 3, số nguyên tố nào chia cho 6 cũng dư 1 hoặc 5. Tích của những số dư 1 thì lại dư 1, nên $6N-1$ cần ít nhất một thừa số nguyên tố dư 5. Nhưng hai số dư 5 nhân với nhau được một số dư 1, chẳng hạn $25=5\cdot5$. 2. Không. Quy tắc chỉ nói về các số nguyên tố không là ước của $n$, mà 3 là ước của 6. Số 7 thì dư 1, đúng như đã hứa. 3. Không có nhà nào. Số như thế chia hết cho 3, mà số nguyên tố duy nhất chia hết cho 3 là chính số 3, chia cho 9 dư 3.
:::

## Ghi chú lịch sử

**Một định lý đơn giản chưa có chứng minh.** Năm 1785 Adrien-Marie Legendre nói rằng sau mỗi cánh cửa mở có vô số số nguyên tố, nhưng ông không đưa ra chứng minh. Ngày 27 tháng 7 năm 1837, Gustav Lejeune Dirichlet đọc một chứng minh trước Viện Hàn lâm Berlin. "Cho đến nay chưa có chứng minh nào cho định lý đơn giản này," ông viết trong bài. Ông làm việc với những tổng vô hạn theo các số nguyên tố, mỗi cửa một tổng, và chỉ ra rằng không tổng nào dừng ở một mức hữu hạn. Cái bát trên xe của bà Tullakarr là trường hợp đơn giản nhất của cách làm ấy.

*Nguồn: P. G. Lejeune Dirichlet, bài báo năm 1837 về các số nguyên tố trong cấp số cộng, bản dịch tiếng Anh của R. Stephan, arXiv 0808.1408, và MacTutor, "Adrien-Marie Legendre".*

**Bức thư về cuộc đua.** Ngày 23 tháng 3 năm 1853, Pafnuty Chebyshev viết cho Paul Fuss rằng có "một sự khác biệt đáng chú ý trong cách các số nguyên tố chia ra hai dạng $4n+3$, $4n+1$". Theo ông, dạng thứ nhất có nhiều số hơn hẳn dạng thứ hai. Andrew Granville và Greg Martin kể lại cuộc đua vẫn chạy từ đó đến nay. Đội bên trái dẫn trước lần đầu ở 26 861, và ngay số nguyên tố kế tiếp thì tỉ số lại hòa. Phải đi thật lâu mới thấy hai phần bằng nhau.

*Nguồn: A. Granville và G. Martin, "Prime Number Races", arXiv math/0408319.*
