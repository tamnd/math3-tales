---
title: Vẫn máy ấy, kim biết quay
form: 2
quote: "Tôi trả lại cái gương, vì trước mọi thứ lúc nào cũng có một người đứng chắn. Họ gửi gương lại cho tôi, kèm một chiếc lược."
by: "Trích thư gửi một cửa hàng"
---

Máy nào bị trả về phòng ghép nối cũng được dán một tấm nhãn có hai dòng, một dòng ghi bệnh, một dòng ghi cách chữa. Ở dòng đầu, khách hàng đã viết: *Không giữ nguyên đường thẳng nào.* Dòng thứ hai còn để trống.

Bệnh thì có thật. Tấm biển là $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, và cỗ máy quay mọi mũi tên đi $90$ độ. Trừ $\mathbf 0$ ra, quay như thế thì chẳng mũi tên nào còn nằm trên đường thẳng của mình. Trị riêng phải là nghiệm của $t^2+1$, mà không có số thực nào bình phương lên bằng $-1$.

![Hình 1. Ba mũi tên và nơi mà phép quay một phần tư vòng đưa chúng tới. Mũi tên nét đứt cùng màu là kết quả. Không mũi tên nào ở lại đường thẳng của mình.](figs/01-vi.svg)

Khách hàng đã cấm sửa tấm biển. Ông giữ quầy đọc câu ấy hai lần, gật đầu, rồi đặt cỗ máy lên khay phải mà không mở nắp. Theo ông, máy chẳng hỏng gì cả. Có nghèo nàn là ở các cú đẩy.

## Một cú đẩy, hai hàng

Trên giấy thì có một lối đi nhanh. Ta viết một bộ số có cả số phức, chẳng hạn $(1;\ -i)$, rồi áp tấm biển vào như thường lệ. Số thứ nhất là $0\cdot1+(-1)\cdot(-i)=i$, số thứ hai là $1\cdot1+0\cdot(-i)=1$. Mà $(i;\ 1)$ bằng $i$ lần $(1;\ -i)$, vì $i\cdot(-i)=1$. Vậy đây là một đường thẳng được cỗ máy giữ nguyên, với trị riêng $i$.

Nhưng với một cỗ máy thật thì cú đẩy là một cú gõ. "Xưa nay chưa ai gõ $i$ lần cả," giáo sư Abel nói. Nếu cú đẩy là một đa thức hệ số thực, hay bất cứ thứ gì chỉ nhân được với số thực, thì chẳng rõ $i$ lần thứ ấy nghĩa là gì. Ta cần một cách dùng được cho mọi không gian thực $V$, và không ai phải chọn thanh đo cho không gian ấy.

Ông giữ quầy có sẵn đúng món cần dùng: một cặp. Các số phức cộng được với nhau và nhân được với số thực, nên chúng cũng làm thành một không gian trên trường số thực. Không gian này có số chiều $2$, hai món lẻ là $1$ và $i$. Ông đặt các số phức lên khay trái, đặt không gian các cú đẩy lên khay phải. Tấm phiếu trông ra sao? Một cặp $(a+bi)\otimes\mathbf v$ tách được thành $1\otimes a\mathbf v$ và $i\otimes b\mathbf v$, vì $a$ và $b$ là số thực nên được bước qua quầy. Nếu phiếu là tổng của nhiều cặp thì ta tách từng cặp một. Vậy tấm phiếu nào cũng có một hàng cho $1$, một hàng cho $i$, và trong mỗi hàng là một cú đẩy thực bình thường:

$$1\otimes\mathbf x+i\otimes\mathbf y\qquad\text{viết gọn là}\qquad\mathbf x+i\,\mathbf y$$

Ở đây $\mathbf x$ và $\mathbf y$ là hai cú đẩy trọn vẹn, không phải hai con số. Như vậy một cú đẩy phức là hai cú đẩy thực xếp thành hai hàng, và không ai phải gõ $i$ lần. Bộ số $(1;\ -i)$ có hai hàng là $(1;\ 0)$ và $(0;\ -1)$.

Giờ thì mỗi bên lo một nửa, như ở truyện 11.4. Cỗ máy làm việc với nửa phải, nghĩa là làm việc với từng hàng. Phép nhân với $i$ làm việc với nửa trái. Phép nhân ấy đổi $1$ thành $i$ và đổi $i$ thành $-1$, nên $\mathbf x+i\,\mathbf y$ trở thành $-\mathbf y+i\,\mathbf x$. Hai hàng đổi chỗ cho nhau, và một hàng đổi dấu. Vì bên nào cũng chỉ đụng tới nửa của mình, làm bên nào trước cũng được. Nói cách khác, cỗ máy tuyến tính cả với số phức.

| | Hàng của $1$ | Hàng của $i$ |
|---|:---:|:---:|
| Cú đẩy | $(1;\ 0)$ | $(0;\ -1)$ |
| Sau khi qua máy | $(0;\ 1)$ | $(1;\ 0)$ |
| Sau khi nhân với $i$ | $(0;\ 1)$ | $(1;\ 0)$ |

Hai dòng cuối giống hệt nhau. Cỗ máy không biết gì về số phức, vậy mà đã làm với cú đẩy này đúng việc mà phép nhân với $i$ vẫn làm.

![Hình 2. Cỗ máy làm việc với từng hàng. Phép nhân với i thì đổi chỗ hai hàng và đổi dấu một hàng. Với cú đẩy này, hai cách cho cùng một bảng.](figs/02-vi.svg)

Tấm biển vẫn là tấm biển cũ. Không gian mới có hai thanh $1\otimes\mathbf e_1$ và $1\otimes\mathbf e_2$, và cỗ máy đưa $1\otimes\mathbf e_1$ tới $1\otimes T\mathbf e_1$, với đúng những con số như trước. Số chiều cũng không đổi. Trước kia một cú đẩy thực cần hai số thực, bây giờ một cú đẩy phức cần hai số phức. Chỉ người vẫn đếm bằng số thực mới thấy $2\cdot2=4$.

Còn các mặt số thì sao? Mặt số kiểu cũ cho ta một số thực, nên kim trên mặt số chỉ có thể dài ra hay ngắn lại trên một đường thẳng. Số phức thì có độ dài và có hướng, nên kim có thể chĩa về bất cứ phía nào. Hãy đặt $(1;\ -i)$ lên hai mặt số như thế. Mỗi nhịp, cả hai số đều được nhân với $i$, mà nhân với $i$ là quay kim một phần tư vòng.

![Hình 3. Hai mặt số với cú đẩy (1; -i). Mỗi nhịp, cả hai kim đều quay một phần tư vòng và giữ nguyên độ dài.](figs/03-vi.svg)

Ở dòng *Cách chữa*, ông giữ quầy viết: *Đã ghép các cú đẩy với số phức. Không động đến tấm biển.*

## Ai được bước qua mặt quầy?

Oliver muốn xem các số phức làm gì với nhau, bèn đặt $i$ lên cả hai khay. Tấm phiếu thứ nhất là $i\otimes1$, tấm thứ hai là $1\otimes i$. Ở những truyện trước, con số vẫn bước qua được mặt quầy. Vậy hai tấm phiếu này có phải là một không?

Không. Các cặp này được ghép trên trường số thực, nên chỉ số thực mới được bước qua. Số $5$ trong $5i\otimes1=i\otimes5$ thì đổi bên được. Còn $i$, với quầy này, không được coi là con số, mà là một trong hai món lẻ nằm trên khay. Vậy bảng có bốn ô, $1\otimes1$, $1\otimes i$, $i\otimes1$ và $i\otimes i$, và hai tấm phiếu kia có số $1$ ở hai ô khác nhau. Giả như ông giữ quầy làm việc trên trường số phức thì $i$ được tự do bước qua, và bảng chỉ còn đúng một ô.

Vì thế, chỗ nào có thể gây nhầm lẫn thì người ta viết tên trường ngay dưới dấu: $\mathbb C\otimes_{\mathbb R}\mathbb C$ có số chiều $4$ trên trường số thực, còn $\mathbb C\otimes_{\mathbb C}\mathbb C$ chỉ là $\mathbb C$, có số chiều $2$ trên trường số thực.

::: {.verse}
**Máy gửi trả**

| Máy về kèm một lá thư:
| "Đường nào cũng lệch, hình như hỏng rồi."
| Ông xem tấm biển một hồi,
| Số nào để đó, chỉ bồi một hàng.
| Từ nay máy chạy đàng hoàng,
| Hai đường giữ thẳng, nhịp nhàng chẳng sai.
:::

## Cỗ máy thực được lợi gì?

Chuyện này có cho ta biết thêm gì về cỗ máy thực không? Ta hãy lấy một cỗ máy quay không đều bằng, rồi xem thử.

$$T=\begin{pmatrix}3&-4\\2&-1\end{pmatrix}$$

Trị riêng của cỗ máy là các nghiệm của $t^2-2t+5$, tức là $1+2i$ và $1-2i$. Cú đẩy $(2;\ 1-i)$ đi tới $(2+4i;\ 3+i)$, đúng bằng $1+2i$ lần cú đẩy ấy. Bây giờ ta đọc lại chuyện này theo từng hàng. Cú đẩy là $\mathbf x+i\,\mathbf y$ với hai cú đẩy thực $\mathbf x=(2;\ 1)$ và $\mathbf y=(0;\ -1)$. Một mặt, cỗ máy cho $T\mathbf x+i\,T\mathbf y$. Mặt khác, ta nhân ra:

$$(1+2i)(\mathbf x+i\,\mathbf y)=(\mathbf x-2\mathbf y)+i\,(2\mathbf x+\mathbf y)$$

Bảng chỉ có một hàng cho $1$ và một hàng cho $i$, nên từng hàng phải bằng nhau:

$$T\mathbf x=\mathbf x-2\mathbf y=(2;\ 3)\qquad T\mathbf y=2\mathbf x+\mathbf y=(4;\ 1)$$

Cả hai đẳng thức đều nói về những cú đẩy thực. Chúng cho biết $T$ đưa mặt phẳng của $\mathbf x$ và $\mathbf y$ vào chính mặt phẳng ấy, và đưa như thế nào. Nếu đo bằng hai thanh $\mathbf x$, $\mathbf y$ và vẽ hai thanh này vuông góc, dài bằng nhau, thì cỗ máy kéo dài mọi thứ lên $\sqrt5$ lần và quay đi khoảng $63{,}4$ độ. Đó chính là độ dài và góc của $1+2i$. Chỉ có chiều là ngược lại. Góc của số $1+2i$ ngược chiều kim đồng hồ, còn phép quay thì theo chiều kim đồng hồ. Nguyên do là dấu trừ trong $T\mathbf x=\mathbf x-2\mathbf y$: thanh $\mathbf x$ quay ra xa $\mathbf y$. Nếu lấy $-\mathbf y$ làm thanh thứ hai thì phép quay cũng ngược chiều kim đồng hồ.

![Hình 4. Bên trái là các cú đẩy thực như chúng vốn có. Bên phải vẫn là các cú đẩy ấy, đo bằng hai thanh x và y: quay 63,4 độ theo chiều kim đồng hồ và kéo dài căn bậc hai của 5 lần.](figs/04-vi.svg)

Ở đây mặt phẳng ấy là tất cả. Trong một cỗ máy lớn thì đó chỉ là một phần nhỏ, và cỗ máy đưa phần ấy vào chính nó. Ở Số Tám, mặt số $5$ và $6$ chứa phép quay một phần tư vòng của chúng ta. Hai mặt số ấy là mặt phẳng ứng với trị riêng $i$ của Số Tám.

Với mọi cỗ máy thực và mọi trị riêng $a+bi$ mà $b\ne0$, chuyện đều diễn ra như thế. Vì sao $\mathbf x$ và $\mathbf y$ bao giờ cũng sinh ra một mặt phẳng? Nếu cả hai nằm trên một đường thẳng thì cú đẩy phức là $z\,\mathbf w$, tức một số phức $z\ne0$ nhân với một cú đẩy thực $\mathbf w$. Cỗ máy nhân $z\,\mathbf w$ với $a+bi$. Chia cả hai vế cho $z$, ta thấy cỗ máy cũng nhân $\mathbf w$ với $a+bi$. Nhưng cỗ máy thực đưa $\mathbf w$ tới một cú đẩy thực, mà nhân $\mathbf w\ne\mathbf 0$ với một số không thực thì không thể ra cú đẩy thực. Tóm lại, trị riêng thực cho một đường thẳng được giữ nguyên, còn trị riêng không thực cho một mặt phẳng, và trong đó cỗ máy vừa quay vừa kéo dài hay co ngắn.

## Tấm gương và những trường khác

Vì sao còn có trị riêng thứ hai là $1-2i$? Ta hãy đổi $i$ thành $-i$ và $-i$ thành $i$ trên mọi tấm phiếu, tức là đổi dấu hàng thứ hai. Cỗ máy không hay biết gì, vì từng hàng được xử lý riêng. Vậy nếu $\mathbf x+i\,\mathbf y$ được nhân với $1+2i$ thì ảnh trong gương $\mathbf x-i\,\mathbf y$ được nhân với $1-2i$. Các trị riêng không thực của một cỗ máy thực luôn đi thành từng đôi như thế.

![Hình 5. Tấm gương đổi i thành -i. Trị riêng không thực luôn đi cùng ảnh trong gương của mình.](figs/05-vi.svg)

Trên trường khác cũng ghép được như thế. Khay trái nhận mọi trường chứa sẵn các con số của cú đẩy. Ta chọn trường nào có cái nghiệm đang thiếu.

| Các số của cú đẩy | Tấm biển | Đang thiếu | Trên khay trái | Vector riêng mới |
|---|:---:|---|---|:---:|
| Số thực | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | nghiệm của $t^2+1$ | các số phức | $(1;\ -i)$ |
| Số hữu tỉ | $\begin{pmatrix}0&2\\1&0\end{pmatrix}$ | nghiệm của $t^2-2$ | mọi số $p+q\sqrt2$ | $(\sqrt2;\ 1)$ |
| $0$ và $1$, với $1+1=0$ | $\begin{pmatrix}0&1\\1&1\end{pmatrix}$ | nghiệm $w$ của $t^2+t+1$ | $0$, $1$, $w$, $w+1$ | $(1;\ w)$ |

Ta thử lại cột cuối. Ở dòng thứ hai, $(\sqrt2;\ 1)$ đi tới $(2;\ \sqrt2)$, tức là gấp $\sqrt2$ lần. Ở dòng thứ ba chỉ có hai số $0$ và $1$, và $-1$ cũng chính là $1$. Cả $0$ lẫn $1$ đều không phải là nghiệm, nên ta thêm một số mới $w$ với quy tắc $w^2=w+1$. Tấm biển đưa $(1;\ w)$ tới $(w;\ 1+w)$. Đó là $(w;\ w^2)$, tức là $w$ lần $(1;\ w)$. Ở cả ba dòng, tấm biển để nguyên, và số chiều vẫn là $2$.

## Con đường đã đi

![Hình 6. Con đường của truyện này.](figs/06-vi.svg)

Đến tối, văn phòng tầng trên gửi xuống một mẩu giấy. Trong giấy nhờ nhân hai tấm biển cỡ $2$, kèm theo tám xu, mỗi xu cho một phép nhân trong tám phép nhân cần làm. Ông giữ quầy lấy bút chì ra tính một lúc lâu. Rồi ông gửi trả lại một xu. Ông có quên phép nhân nào không?

## Bí mật toán học

> Cho $V$ là một không gian vector thực và $T:V\to V$ là một ánh xạ tuyến tính.
>
> **Phức hóa:** $V_{\mathbb C}=\mathbb C\otimes_{\mathbb R}V$, với $z\,(w\otimes\mathbf v)=(zw)\otimes\mathbf v$ cho mọi số phức $z$. Mỗi phần tử viết được thành $\mathbf x+i\,\mathbf y$ với đúng một cặp $\mathbf x,\mathbf y$ thuộc $V$.
>
> **Ánh xạ** $T_{\mathbb C}=\operatorname{id}\otimes T$ đưa $\mathbf x+i\,\mathbf y$ tới $T\mathbf x+i\,T\mathbf y$. Trong một cơ sở của $V$, ánh xạ này có cùng ma trận với $T$, và $\dim_{\mathbb C}V_{\mathbb C}=\dim_{\mathbb R}V$.
>
> **Mặt phẳng của trị riêng phức:** nếu $T_{\mathbb C}(\mathbf x+i\,\mathbf y)=(a+bi)(\mathbf x+i\,\mathbf y)$, $b\ne0$ và $\mathbf x+i\,\mathbf y\ne\mathbf 0$ thì $\mathbf x,\mathbf y$ độc lập tuyến tính, $T\mathbf x=a\mathbf x-b\mathbf y$ và $T\mathbf y=b\mathbf x+a\mathbf y$.
>
> **Đôi liên hợp:** khi ấy $a-bi$ cũng là trị riêng, với $\mathbf x-i\,\mathbf y$.
>
> **Mở rộng trường hệ số:** với hai trường $F\subset K$, không gian $K\otimes_FV$ là một không gian vector trên $K$ và $\dim_K(K\otimes_FV)=\dim_FV$.

Cách đọc các ký hiệu: chữ nhỏ dưới dấu $\otimes$ là tên của trường mà các số trong đó được bước qua quầy. $\operatorname{id}$ là cỗ máy không thay đổi gì. $\dim_{\mathbb C}$ đếm bằng số phức, $\dim_{\mathbb R}$ đếm bằng số thực. Nếu $V$ có số chiều hữu hạn và khác $\{\mathbf 0\}$ thì $T_{\mathbb C}$ luôn có trị riêng, vì mỗi đa thức khác hằng số đều có nghiệm phức. Ở đây ta thừa nhận định lý này, không chứng minh, như đã làm ở quyển A1.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\mathbf x+i\,\mathbf y$ | Một cú đẩy có hai hàng | Không ai phải gõ $i$ lần |
| $T_{\mathbb C}$ | Cỗ máy làm việc với từng hàng | Vẫn tấm biển ấy, số chiều ấy |
| Vector riêng phức | Hai mặt số có kim biết quay | Một đường thẳng cho phép quay |
| Mặt phẳng của $\mathbf x$ và $\mathbf y$ | Phép quay, đo bằng hai thanh $\mathbf x$ và $\mathbf y$ | Biết cỗ máy thực làm gì ở đó |
| Đôi liên hợp | Tấm gương | Có một trị riêng là có hai |
| $\otimes_{\mathbb R}$ | Ai được bước qua mặt quầy | $i\otimes1\ne1\otimes i$ |

## Thử nghĩ xem

1. Tấm biển $\begin{pmatrix}0&-4\\1&0\end{pmatrix}$ có trị riêng $2i$ với cú đẩy $(2i;\ 1)$. Hai hàng là hai cú đẩy thực nào, và cỗ máy đưa chúng tới đâu?
2. Viết $(2+i)\bigl((1-i)\otimes\mathbf e_1\bigr)$ dưới dạng $\mathbf x+i\,\mathbf y$.
3. Vì sao một cỗ máy thực cỡ $3$ bao giờ cũng giữ nguyên một đường thẳng thực?

::: {.answers}
**Lời giải.** 1. $\mathbf x=(0;\ 1)$ và $\mathbf y=(2;\ 0)$. Với $a=0$ và $b=2$, ta có $T\mathbf x=-2\mathbf y=(-4;\ 0)$ và $T\mathbf y=2\mathbf x=(0;\ 2)$, khớp với tấm biển. 2. $(2+i)(1-i)=3-i$, vậy kết quả là $3\mathbf e_1+i\,(-\mathbf e_1)$. 3. Đa thức đặc trưng có ba nghiệm phức, tính cả số lần lặp. Các nghiệm không thực đi thành từng đôi, mà ba là số lẻ. Vậy ít nhất một nghiệm là số thực, và trị riêng ấy có một vector riêng thực.
:::

## Ghi chú lịch sử

**Hai vector thực, một vector nhân với $i$.** Năm 1901, E. B. Wilson xuất bản một cuốn giáo trình soạn theo bài giảng của J. W. Gibbs. Gần cuối sách, ông lấy độ dịch chuyển của một sóng, cộng với vận tốc đã chia cho một số cố định rồi nhân với $\sqrt{-1}$, và gọi kết quả là "bivector" hay vector ảo. Ông viết rằng đó là tổng hình thức của hai vector thực, trong đó một vector được nhân với đơn vị ảo. Ấy chính là tấm phiếu có hai hàng. Ông thấy cách viết này rất tiện cho dao động elip, khi một điểm chạy vòng theo một đường elip.

*Nguồn: E. B. Wilson, "Vector Analysis", soạn theo bài giảng của J. W. Gibbs, 1901, các trang 427 đến 429.*

**Những cặp số.** Ngày 4 tháng 11 năm 1833, William Rowan Hamilton đọc trước Viện Hàn lâm Hoàng gia Ireland một bài báo, trong đó số phức được coi là cặp có thứ tự gồm hai số thực. Nhìn theo cách ấy thì số phức chẳng có gì là ảo: $a+bi$ là cặp $(a;\ b)$ cùng với một quy tắc nhân. Khay trái của chúng ta dùng đúng ý này, vì khay chỉ đòi hỏi những thứ cộng được với nhau và nhân được với số thực.

*Nguồn: "Sir William Rowan Hamilton", MacTutor, Đại học St Andrews.*
