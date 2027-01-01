---
title: Họ một mặt số, ta hai mặt số
form: 2
quote: "Gửi ca ngày: lại có ai rộng rãi bỏ thêm lọ vào giỏ của chúng tôi. Xin thôi giùm."
by: "Ca đêm, mảnh giấy cài trên quai giỏ"
---

Tấm thẻ đổi là vì vừa đổi ca. Ở Xưởng Tối lúc nào cũng tối, nên ca đêm muốn bắt đầu lúc nào thì bắt đầu, và thường là sau bữa trưa. Sáng nào ca ngày cũng treo lên cửa tấm thẻ ghi số 2, trưa nào ca đêm cũng gỡ xuống rồi treo tấm thẻ ghi số 1, và hai bên đã bực nhau vì chuyện ấy từ nhiều năm nay.

Sau cánh cửa là những số có dạng $a+bi$, chẳng hạn $3+2i$, với $i\cdot i=-1$. Ở lớp người ta gọi đó là số phức, còn ca đêm gọi là số xoay. Ca đêm có một mặt số dành cho loại số này, kim dài ra ngắn lại được, nên đầu kim tới được mọi điểm của mặt phẳng. Một mặt số như thế là đủ, nên tấm thẻ ghi số 1.

Ca ngày không biết loại mặt số ấy. Họ tính bằng số thực thông thường, và với cùng chiếc kệ này họ cần hai mặt số. Một mặt cho biết sang phải bao nhiêu, một mặt cho biết lên trên bao nhiêu. Với $3+2i$, hai mặt số chỉ 3 và 2.

![Hình 1. Giữa trưa. Ca ngày mang số 2, ca đêm mang số 1, mà chỉ có một cây đinh.](figs/01-vi.svg)

Rắc rối nhất là cái giỏ cạnh cửa, nơi cất cơ sở của chiếc kệ. Buổi tối trong giỏ có một lọ, nhãn ghi 1. Buổi sáng ca ngày bỏ thêm lọ $i$ vào. Buổi trưa ca đêm lại lấy lọ ấy ra. Oliver biết ngay là lỗi của ai. Trong bóng tối thì đếm dễ nhầm, vậy là ca đêm đã bỏ sót.

Trong hai ca, ca nào đã nhầm?

## Hai mảnh giấy, một cái giỏ

![Hình 2. Cùng một số 3 + 2i, trên một mặt số của ca đêm và trên hai mặt số của ca ngày.](figs/02-vi.svg)

Trước hết Alice nhờ ca đêm lấy $3+2i$ mà chỉ dùng lọ 1. Chỉ một thoáng là xong. Lấy một lượng bằng $3+2i$ từ lọ ấy, vì $(3+2i)\cdot1=3+2i$. Cứ thế thì số nào trên kệ cũng lấy được, và thêm lọ thứ hai là thừa. Lọ $i$ chẳng thêm được gì, vì đó là $i$ lần lọ 1.

Rồi cô nhờ ca ngày làm đúng việc ấy. Họ được lấy 3 lần lọ 1, hoặc một nửa, hoặc $-2$ lần. Nhưng tất cả đều nằm trên một đường thẳng, mà $3+2i$ thì không nằm trên đó. Ở đây lọ $i$ không phải là bội của lọ 1, vì $i$ không có trong những số mà ca ngày được dùng. Với cả hai lọ thì họ với tới tất cả: $3\cdot1+2\cdot i$. Và $a\cdot1+b\cdot i$ chỉ bằng 0 khi cả $a$ lẫn $b$ bằng 0, nên hai lọ độc lập tuyến tính.

![Hình 3. Những gì với tới được chỉ bằng lọ 1. Ca đêm với tới cả mặt phẳng, ca ngày chỉ tới được một đường thẳng.](figs/03-vi.svg)

| Ca | Số được dùng làm lượng | Cơ sở | Số chiều |
|---|---|---|---|
| đêm | mọi số $a+bi$ | 1 | 1 |
| ngày | các số thực | 1 và $i$ | 2 |

Không ai nhầm cả. Đồ vật trên kệ vẫn là những thứ ấy, cộng với nhau vẫn theo cách ấy. Chỉ có điều những số được dùng làm lượng thì ít hơn, mà ít lượng hơn thì cần nhiều lọ hơn. Vậy số chiều của một không gian là số chiều *trên một trường*, và người ta ghi trường ấy ở bên dưới:

$$\dim_{\mathbb C}\mathbb C=1,\qquad\dim_{\mathbb R}\mathbb C=2$$

Chuyển từ trường lớn về trường nhỏ hơn được gọi là **thu hẹp trường vô hướng**. Vô hướng là những số được dùng làm lượng. Làm thế không phạm điều nào trong tám điều luật, bởi điều gì đúng với mọi $a+bi$ thì cũng đúng với các số thực nằm trong đó.

::: {.verse}
**Hai mảnh giấy trên một cái giỏ**

| Đêm rằng: giỏ có lọ thừa,
| Vì i lần một là vừa ra i.
| Ngày rằng: như thế ích gì,
| Một mình lọ một nằm lì đường ngang.
|
| Hai ca tính rất đàng hoàng,
| Kệ đồ vẫn thế, rõ ràng khác chi.
| Số ca ngày có ít đi:
| Đêm cần một lọ, ngày thì cần hai.
:::

Nếu ca đêm đủ dùng với $n$ lọ thì bên cạnh mỗi lọ $e$, ca ngày đặt thêm lọ $ie$. Chẳng hạn không gian các cặp số phức, $\mathbb C^2$, ban ngày có cơ sở

$$(1,0),\quad(i,0),\quad(0,1),\quad(0,i),$$

và $(1+i,2)$ ban ngày có các lượng 1, 1, 2, 0. Ban đêm số chiều là $n$ thì ban ngày là $2n$. Máy tính cũng theo ca ngày: máy ghi mỗi số phức bằng hai số thông thường, nên một tín hiệu gồm 1000 số phức cần 2000 chỗ.

## Cỗ máy chỉ một ca công nhận

Ca đêm có một cỗ máy nhân với $1+i$. Tấm biển của máy chỉ có đúng một số, $1+i$. Ca ngày thì xem hai lọ của mình biến thành gì: 1 thành $1+i$, còn $i$ thành $i\cdot(1+i)=-1+i$. Đó là hai cột của tấm biển ca ngày:

$$\begin{pmatrix}1&-1\\1&1\end{pmatrix}$$

Máy này quay mọi thứ đi 45 độ và kéo giãn $\sqrt2$ lần, vì $1+i$ nằm trên đường chéo của hình vuông cạnh 1. Với thừa số $a+bi$, cũng làm như vậy thì được tấm biển có hai hàng là $a,\ -b$ và $b,\ a$.

![Hình 4. Nhân với 1 + i. Hình vuông nét đứt có các đỉnh 0, 1, 1 + i và i được quay 45 độ và to ra.](figs/04-vi.svg)

Trên tấm biển kiểu ấy, hàng dưới chép lại hàng trên, chỉ đổi chỗ và đổi một dấu. Nhưng ca ngày ghi gì lên biển cũng được. Vì vậy họ có những cỗ máy mà ca đêm không công nhận. Nổi tiếng nhất là tấm gương. Gương biến $a+bi$ thành $a-bi$, và tấm biển ca ngày của gương có hai hàng là $1,\ 0$ và $0,\ {-1}$. Gương giữ nguyên phép cộng, và giữ nguyên phép nhân với số thực.

Ca đêm đem số $i$ của mình ra thử. Gương biến 1 thành 1. Vậy nếu gương tuyến tính đối với ca đêm thì $i\cdot1$ phải thành $i$ lần 1, tức là thành $i$. Nhưng gương lại biến $i$ thành $-i$. Do đó gương tuyến tính trên $\mathbb R$ mà không tuyến tính trên $\mathbb C$. Máy nào tuyến tính đối với ca đêm thì cũng tuyến tính đối với ca ngày, còn ngược lại thì không.

![Hình 5. Hai đường đi từ z = 3 + 2i. Nhân với i trước rồi soi gương thì tới phía dưới bên trái, soi gương trước rồi nhân với i thì tới phía trên bên phải.](figs/05-vi.svg)

## Lọ pha từ lọ

Chuyện ấy cũng xảy ra với các độ dài ở truyện 1.4. Ở đây cũng có thể nghĩ tới các ca, ca sau được dùng nhiều số hơn ca trước. Các số $a+b\sqrt2$ với $a$, $b$ hữu tỉ làm thành một trường, $\mathbb Q(\sqrt2)$. Trên trường số hữu tỉ, trường này có cơ sở $1,\sqrt2$ và số chiều 2. Giờ hãy lấy các số $u+v\sqrt3$, trong đó $u$ và $v$ lấy từ $\mathbb Q(\sqrt2)$. Trên trường ấy, cơ sở là $1,\sqrt3$. Quả thật $\sqrt3$ chưa có sẵn trong đó: $(a+b\sqrt2)^2=a^2+2b^2+2ab\sqrt2$ chỉ bằng 3 khi $ab=0$, nếu không thì $\sqrt2$ đã là số hữu tỉ. Khi ấy $3=a^2$ hoặc $3=2b^2$, mà không số hữu tỉ nào làm được. Các số $u+v\sqrt3$ lại làm thành một trường. Chia cho chúng được, vì $(u+v\sqrt3)(u-v\sqrt3)=u^2-3v^2$ nằm trong $\mathbb Q(\sqrt2)$ và chỉ bằng 0 khi $u=v=0$.

Còn trên trường số hữu tỉ? Lúc này chính mỗi lượng $u$ cũng phải pha từ 1 và $\sqrt2$. Vậy cần đến các tích:

| nhân | $1$ | $\sqrt2$ |
|---|---|---|
| $1$ | $1$ | $\sqrt2$ |
| $\sqrt3$ | $\sqrt3$ | $\sqrt6$ |

Bốn lọ. Bốn lọ này với tới tất cả, vì $u+v\sqrt3$ tách được ra theo chúng. Và chúng độc lập tuyến tính: nếu có một cách pha cho ra 0 thì ta gom lại theo 1 và $\sqrt3$. Dấu ngoặc đứng trước mỗi lọ trong hai lọ ấy là một số của $\mathbb Q(\sqrt2)$ và phải bằng 0. Khi đó trong mỗi dấu ngoặc, cả hai lượng đều bằng 0.

![Hình 6. Tòa tháp gồm ba trường. Mỗi bậc thang có số chiều 2, cả tòa tháp có số chiều 2 · 2.](figs/06-vi.svg)

Trong lập luận này chẳng có gì riêng của $\sqrt2$. Cho một trường nhỏ nằm trong một trường lớn có số chiều $k$ trên trường nhỏ, và lấy một không gian có $n$ lọ trên trường lớn. Mỗi vector pha từ $n$ lọ ấy, và mỗi lượng trong đó lại pha từ $k$ số. Vậy $k\cdot n$ tích với tới tất cả. Chúng độc lập tuyến tính cũng vì lý do như trên: trước hết gom theo $n$ lọ, rồi nhìn vào từng dấu ngoặc. Do đó không gian có số chiều $k\cdot n$ trên trường nhỏ. Đó là **quy tắc tháp**. Với 2 và 2 thì không thấy được phải nhân hay phải cộng. Với $\mathbb C^3$ thì thấy: ban đêm là 3, ban ngày là 6 chứ không phải 5.

## Đơn đặt trường sáu số

Gần tối có người đặt một trường gồm sáu số. Ông Forsolk chẳng cần giở sổ ra tra.

Trong một trường chỉ có hữu hạn số, các số $1$, $1+1$, $1+1+1$ và cứ thế tiếp không thể đôi một khác nhau. Vậy đặc số không phải là 0, và theo truyện 1.1 thì đó là một số nguyên tố $p$: cứ cộng thêm 1 mãi, sau $p$ bước sẽ về 0. Vậy đồng hồ $p$ giờ nằm ngay trong trường ấy. Hãy thu hẹp trường vô hướng về chiếc đồng hồ này. Khi đó trường là một không gian trên đồng hồ, có số chiều hữu hạn $n$ nào đó, và theo truyện 1.5 thì có $p^n$ phần tử. Nhưng 6 không phải là lũy thừa của một số nguyên tố, 10 cũng không.

Số 4 thì được, vì $4=2^2$. Vậy một trường bốn phần tử sẽ là một không gian hai chiều trên đồng hồ hai giờ, với cơ sở $1,w$ và các phần tử $0,1,w,w+1$. Chỉ còn thiếu một điều: $w\cdot w$ bằng bao nhiêu. Có bốn phần tử để chọn. Trong một trường, hai số khác 0 không bao giờ có tích bằng 0, nên loại $w\cdot w=0$. Nếu $w\cdot w=w$ thì $w\cdot(w+1)=w+w=0$, còn nếu $w\cdot w=1$ thì $(w+1)\cdot(w+1)=1+w+w+1=0$, vì trên đồng hồ này $1+1=0$. Chỉ còn lại $w\cdot w=w+1$, và cách này dùng được:

| nhân | $1$ | $w$ | $w+1$ |
|---|---|---|---|
| $1$ | $1$ | $w$ | $w+1$ |
| $w$ | $w$ | $w+1$ | $1$ |
| $w+1$ | $w+1$ | $1$ | $w$ |

Hàng nào cũng có số 1, nên chia được cho mọi số khác 0. Các luật khác của trường cũng đúng, có thể kiểm tra từng trường hợp một. Đây chính là trường bốn phần tử đã nhắc ở truyện 1.1. Với mỗi lũy thừa của một số nguyên tố đều có một trường như thế, điều này ta tạm tin. Chứng minh cần biết nhiều hơn về các công thức, và nằm ở tập A4.

![Hình 7. Trường bốn phần tử. Nhân với w thì đi một vòng, từ 1 đến w, đến w + 1 rồi trở về 1.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Con đường của truyện này. Đồ vật giữ nguyên, chỉ những số dùng làm lượng là thay đổi.](figs/08-vi.svg)

::: {.verse}
**Đơn đặt trường sáu số**

| "Đặt trường sáu phần tử!"
| Thủ kho đáp rằng không:
| "Có bốn, năm, bảy, tám,
| Có chín nữa, xếp chồng.
|
| Hai chỉ nhân với hai,
| Ba chỉ nhân cùng ba.
| Sáu đòi cả hai thứ,
| Kho nào tìm cho ra?"
:::

Từ tối hôm ấy, trên cây đinh treo một tấm thẻ mới do Alice viết: *1 trên trường số phức, 2 trên trường số thực.* Hai ca đều đọc và đều gật đầu. Ông Forsolk thì không thuộc ca nào, hoặc thuộc cả hai, vì chiếc ghế của ông kê đúng trên ngưỡng cửa. Ông đẩy qua mặt quầy cái tay quay của ổ khóa cũ, kèm ba đồng xu và một tờ giấy kẻ ô. Ai muốn tự tay thử, khỏi phiền tới ông?

## Bí mật toán học

> Cho $K$ là một trường, $F$ là một trường nhỏ hơn nằm trong $K$, và $V$ là một không gian vector trên $K$.
>
> **Thu hẹp trường vô hướng:** vẫn tập hợp $V$ với phép cộng cũ, nhưng chỉ các số của $F$ được dùng làm lượng. Đó là một không gian vector trên $F$. Mọi ánh xạ $K$-tuyến tính đều là $F$-tuyến tính, nhưng ngược lại thì không phải lúc nào cũng đúng.
>
> **Bậc của mở rộng:** $[K:F]=\dim_FK$.
>
> **Quy tắc tháp:** nếu $a_1,\dots,a_k$ là một cơ sở của $K$ trên $F$ và $v_1,\dots,v_n$ là một cơ sở của $V$ trên $K$ thì các tích $a_iv_j$ là một cơ sở của $V$ trên $F$. Do đó $\dim_FV=[K:F]\cdot\dim_KV$.
>
> **Ví dụ:** $\dim_{\mathbb R}\mathbb C^n=2n$, với cơ sở $e_1,ie_1,\dots,e_n,ie_n$.
>
> **Trường hữu hạn:** một trường hữu hạn có $p^n$ phần tử, trong đó số nguyên tố $p$ là đặc số và $n$ là số chiều trên đồng hồ $\mathbb F_p$.

Cách đọc các ký hiệu: $\mathbb R$ là trường số thực, $\mathbb C$ là trường số phức, $\mathbb Q$ là trường số hữu tỉ. Ký hiệu $[K:F]$ đọc là "bậc của $K$ trên $F$" và không liên quan gì đến phép chia. $K$-tuyến tính nghĩa là mọi số của $K$ đều đưa được ra ngoài dấu ánh xạ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số chiều trên một trường | Một cây đinh, hai tấm thẻ | Nói số chiều thì nói luôn được dùng những số nào |
| Thu hẹp trường vô hướng | Vẫn chiếc kệ ấy, sang ca sau | Tính bằng số thực trong một không gian phức |
| $K$-tuyến tính và $F$-tuyến tính | Tấm gương chỉ ca ngày công nhận | Hỏi xem một ánh xạ tuyến tính đối với ai |
| Quy tắc tháp | Lọ pha từ lọ | Tìm số chiều qua hai bước |
| $p^n$ phần tử | Đơn đặt trường sáu số | Biết trường hữu hạn nào không thể có |

## Thử nghĩ xem

1. Với vector $(2-i,3i)$ trong $\mathbb C^2$, ca ngày cần bốn lượng nào? Và ban ngày $\mathbb C^5$ có số chiều bao nhiêu?
2. Tấm biển ca ngày của phép "nhân với $2-3i$" trông thế nào? Hãy thử lại với số $1+i$.
3. Một trường 8 phần tử có chứa được trường 4 phần tử không?

::: {.answers}
**Lời giải.** 1. Trong cơ sở $(1,0),(i,0),(0,1),(0,i)$, các lượng là $2,-1,0,3$. Ban ngày $\mathbb C^5$ có số chiều $2\cdot5=10$. 2. Số 1 thành $2-3i$, còn $i$ thành $3+2i$, nên tấm biển là $\begin{pmatrix}2&3\\-3&2\end{pmatrix}$. Với $1+i$, ban ngày là $(1,1)$, tấm biển cho $(5,-1)$, và đúng là $(2-3i)(1+i)=5-i$. 3. Không. Nếu chứa được thì trường 8 phần tử là một không gian trên trường 4 phần tử, có số chiều $n$ nào đó, và có $4^n$ phần tử. Nhưng $4^1=4$ và $4^2=16$.
:::

## Ghi chú lịch sử

**Bộ đôi và bộ ba.** Ngày 4 tháng 11 năm 1833, William Rowan Hamilton đọc trước Viện Hàn lâm Hoàng gia Ireland một bài báo, trong đó ông viết số phức thành cặp số thực. Như vậy ông đã đặt hai mặt số vào chỗ của một. Sau đó ông muốn nhân cả những bộ ba số. Sáng nào các con cũng hỏi ông đã nhân được chưa, và ông phải đáp rằng ông mới chỉ biết cộng và trừ. Ngày 16 tháng 10 năm 1843, ông tìm ra cách làm với bốn số. Đó là các quaternion, và với chúng thì thừa số nào đứng trước lại là chuyện quan trọng.

**Bốn không chia hết cho ba.** Chỉ dùng thước thẳng và compa, có dựng được cạnh của hình lập phương có thể tích gấp đôi không? Năm 1837, Pierre Wantzel là người đầu tiên chứng minh rằng không. Nói theo truyện này: mỗi bước dựng bằng thước và compa dẫn tới một trường có số chiều nhiều nhất là 2 trên trường trước đó, nên sau mọi bước, số chiều là một lũy thừa của 2. Nhưng $\sqrt[3]2$ thuộc về một trường có số chiều 3, và theo quy tắc tháp thì 3 phải là ước của lũy thừa ấy, mà điều đó không thể. Chi tiết nằm ở tập A5.

*Nguồn: J. J. O'Connor và E. F. Robertson, "William Rowan Hamilton" và "Pierre Laurent Wantzel", MacTutor, University of St Andrews.*
