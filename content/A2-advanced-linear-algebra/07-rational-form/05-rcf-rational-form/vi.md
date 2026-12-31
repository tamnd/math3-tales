---
title: Tấm biển hai khối
form: 2
quote: "Bánh thì cháy rồi, nhưng công thức vẫn còn đây. Khách của tôi bảo hai thứ không giống nhau lắm."
by: "Một chủ nhà, trước tám vị khách đang đói"
---

"Đi đám cưới rồi", bà thợ khuôn nói và đẩy ngăn kéo số mười bốn vào. Có ai bên xưởng đúc đã mượn tấm biển đồng làm khay bưng bánh. Đấy là thứ Bảy. Hôm nay đã thứ Ba, và cỗ máy cần tấm biển ấy đang đứng im. Trong ngăn chỉ còn một chiếc khăn giấy viền bạc. Ngoài ngăn thì tấm nhãn vẫn nguyên, nét chữ của bà ngay ngắn: $x-2,\ \ x^2-4x+4$. Oliver đòi sang xưởng đúc lục tìm. Alice thì đọc lại tấm nhãn lần nữa.

Mất tấm biển, chỉ còn cái nhãn, liệu có dựng lại được cỗ máy không?

## Nhãn kể được những gì

Từ mục 7.4, mỗi ngăn kéo đều có một tấm nhãn. Trên đó là danh sách nhân tử bất biến của cỗ máy, tức là những đa thức còn lại sau khi dọn bảng $xI-A$. Đa thức trước là ước của đa thức sau. Ở đây đa thức thứ hai là $x^2-4x+4=(x-2)^2$, đúng là bội của $x-2$. Một tấm nhãn như thế kể được bao nhiêu chuyện?

| Trên nhãn ghi | Cỗ máy thế nào |
|---|---|
| Hai đa thức | Cần hai cú gõ, và hai là đủ |
| Bậc $1$ và bậc $2$ | $1+2=3$ mặt số |
| Đa thức cuối $x^2-4x+4$ | Công thức này làm rỗng mọi gói hàng |
| Tích $(x-2)^3$ | Đa thức đặc trưng |

Kể vậy cũng khá, Oliver nhận xét, nhưng chín con số trên tấm biển thì nhãn không nhắc. Có khi cả trăm tấm biển khác nhau cùng mang nhãn này, biết tấm nào mà đoán?

Chẳng cần đoán. Chỉ cần một tấm biển mang đúng nhãn này, miễn là mọi tấm mang nhãn này đều là cùng một cỗ máy. Trong hai việc ấy, việc đầu làm một loáng là xong.

![Hình 1. Ngăn kéo số mười bốn hôm thứ Ba. Biển đã đi vắng, nhãn vẫn còn.](figs/01-vi.svg)

## Dựng biển từ nhãn

Ở mục 7.2 có một loại biển viết ra được ngay, khỏi phải tính: ma trận đồng hành. Công thức nằm ở cột cuối với dấu đổi ngược, ngay dưới đường chéo là các số $1$, chỗ còn lại là $0$. Với $x-2$, đó là tấm biển chỉ có một con số $2$. Với $x^2-4x+4$, cột cuối là $-4$ và $4$. Alice đặt hai tấm vào chung một khung, tấm nào có mặt số của tấm ấy, rồi điền $0$ vào chỗ trống:

$$R=\begin{pmatrix}2&0&0\\0&0&-4\\0&1&4\end{pmatrix}$$

Mặt số 1 là một cỗ máy riêng, chỉ biết nhân đôi. Mặt số 2 và 3 là cỗ máy thứ hai. Hai máy chẳng nghe thấy gì của nhau. Oliver lắp tấm biển mới vào cỗ máy trên bàn thợ rồi đẩy một cái. Máy chạy.

![Hình 2. Từ nhãn tới biển. Mỗi đa thức trên nhãn thành một khối, bậc của đa thức là cỡ của khối.](figs/02-vi.svg)

Tấm biển ghép từ những khối như thế, mỗi đa thức trong danh sách góp một ma trận đồng hành, được gọi là **dạng chuẩn hữu tỉ**. Từ đây ta gọi tắt là dạng hữu tỉ.

::: {.verse}
**Cái khay bánh cưới**

| Tấm khuôn đi cưới chưa về
| Ngăn còn bỏ ngỏ, nhãn kề một bên
| Đọc từng công thức ghi trên
| Dựng từng khối một, đặt liền cạnh nhau
|
| Ô này chuyển xuống ô sau
| Cột rìa đổi dấu, máy đâu kém gì
:::

## Tấm biển trở về

Buổi trưa, một chú bé bên xưởng đúc đem trả tấm biển cũ. Ở góc còn dính tí kem bơ. Bà thợ khuôn lau sạch rồi đặt hai tấm cạnh nhau.

$$A=\begin{pmatrix}2&1&0\\0&2&0\\0&0&2\end{pmatrix}\qquad R=\begin{pmatrix}2&0&0\\0&0&-4\\0&1&4\end{pmatrix}$$

Thế là dựng sai rồi, Oliver kêu. Có hàng nào giống hàng nào đâu.

Nhưng các con số trên biển còn tùy vào cách chọn mặt số. Alice thử tìm những mặt số khác cho cỗ máy cũ, sao cho đọc trên đó thì ra đúng các số của $R$. Khối cỡ 2 cần một cú gõ mà $x-2$ không làm rỗng được. Công thức $x-2$ biến $(a,b,c)$ thành $(b,0,0)$, vậy mũi tên nào có $b\neq0$ cũng dùng được. Cô chọn $v=(0,1,0)$. Sau một nhịp ta có $(1,2,0)$, sau hai nhịp có $(4,4,0)$, mà mũi tên này trộn được từ hai mũi tên trước:

$$(4,4,0)=-4\,(0,1,0)+4\,(1,2,0)$$

Kia rồi, $-4$ và $4$. Khối cỡ 1 thì ngược lại, cần một cú gõ mà $x-2$ làm rỗng được, và cú gõ ấy phải nằm ngoài căn phòng của $v$. Mũi tên $w=(0,0,1)$ là một cú gõ như thế: một nhịp biến $w$ thành $(0,0,2)$. Vậy lấy $w$, $v$ và $v$ sau một nhịp làm ba mặt số mới thì cỗ máy cũ hiện ra đúng tấm biển $R$. Ba mũi tên này độc lập, và chúng chính là chiếc chìa nối hai tấm biển. Cái khay bánh cưới và tấm biển dựng từ nhãn là một cỗ máy.

![Hình 3. Hai cú gõ. Một cú trở lại ngay trên đường thẳng của mình, cú kia cần tới hai mặt số.](figs/03-vi.svg)

Cú gõ thứ hai có cần chọn kỹ đến thế không? Oliver thử $(0,1,1)$. Nhịp sau cho $(1,2,2)$, vậy cú này cũng lấp đầy một mặt phẳng. Nhưng lấy $(1,2,2)$ trừ đi hai lần cú gõ thì còn $(1,0,0)$, mà mũi tên này cũng nằm trong căn phòng của $v$. Hai mặt phẳng cắt nhau theo một đường thẳng. Trong không gian, hai mặt phẳng cùng qua $\mathbf 0$ đành phải vậy. Ghép hai phòng ấy lại thì đường thẳng chung bị đếm hai lần, và máy ba mặt số bỗng có bốn, thừa một. Căn phòng thứ hai chỉ được chung với căn phòng thứ nhất mỗi vector $\mathbf 0$.

![Hình 4. Một cú gõ thứ hai chọn khéo và một cú chọn vụng. Căn phòng của w rời ngay mặt phẳng của v, căn phòng của cú gõ vụng thì chung với nó một đường thẳng.](figs/04-vi.svg)

## Vì sao lần nào cũng được

Đó mới là một cỗ máy. Muốn nói về các máy khác, ta trở lại cái bảng ở mục 7.3. Mỗi cột của $xI-A$ là một đơn hàng giao gói rỗng, và dọn dẹp là đổi chúng thành những đơn khác của cùng cỗ máy. Dọn xong thì mỗi đơn chỉ còn nhắc tới một cú gõ. Với cái khay bánh, ta đọc được thế này:

| Trên đường chéo | Đọc như một đơn hàng | Cú gõ ấy còn lại gì |
|---|---|---|
| $1$ | Một lần cú gõ thứ nhất là $\mathbf 0$ | Không mặt số nào |
| $x-2$ | $x-2$ làm rỗng cú gõ thứ hai | Căn phòng một mặt số |
| $(x-2)^2$ | $(x-2)^2$ làm rỗng cú gõ thứ ba, ngắn hơn thì không được | Căn phòng hai mặt số |

Không còn đơn nào buộc hai cú gõ vào nhau. Vì vậy các căn phòng đứng cạnh nhau và chỉ chung mỗi $\mathbf 0$, còn trong từng phòng thì các nhịp của cú gõ làm mặt số. Đọc trên những mặt số ấy, mỗi khối là một ma trận đồng hành. Thế là trên trường nào cũng vậy, cỗ máy nào cũng có dạng hữu tỉ.

Và chỉ có một. Đem một tấm biển $R$ ghép từ các khối như thế ra dọn bảng $xI-R$, ta lại thu về đúng danh sách của nó. Danh sách khác tức là nhãn khác, mà mục 7.4 đã cho thấy khác nhãn thì khác máy. Câu hỏi Alice ghi ở mặt sau tờ phiếu vậy là có lời đáp. Hai tấm biển chung một danh sách thì cả hai cùng là một máy với tấm $R$ ấy, nên chúng là một máy. Danh sách bằng nhau thì mở được cửa, khác nhau thì cửa đóng.

Bà thợ khuôn chỉ cần có thế. Mỗi danh sách một ngăn kéo, mỗi ngăn kéo một tấm biển, và từ nay cứ việc cho đám cưới mượn.

## Ngăn kéo cho Số Tám

Số Tám là cỗ máy lớn ở đáy Xưởng Tối. Máy có tám mặt số, và người ta chỉ biết nó qua từng nhịp chạy. Hai đa thức của máy thì ta đã có từ Chương 5:

$$m=x^3(x^2+1)(x^2+x+1),\qquad \chi=x\cdot m$$

Đa thức cuối danh sách là $m$, bậc $7$. Nhân cả danh sách thì được $\chi$, bậc $8$. Phần cho các đa thức đứng trước chỉ còn $x$, vậy nhãn là $x,\ m$. Khai triển ra, $m=x^7+x^6+2x^5+x^4+x^3$. Dạng hữu tỉ có một khối cỡ 1 mang con số $0$, và một khối cỡ 7 có cột cuối là $0,0,0,-1,-1,-2,-1$.

![Hình 5. Dạng hữu tỉ của Số Tám: một khối cỡ 1 và một khối cỡ 7. Chỗ để trống là 0.](figs/05-vi.svg)

Alice xuống tận nơi và gõ cùng lúc vào mặt số 3, 5 và 7. Đây là cú gõ và ba nhịp đầu:

| Nhịp | Mặt số 1 đến 3 | Mặt số 4 | Mặt số 5, 6 | Mặt số 7, 8 |
|---|---|---|---|---|
| 0 | $0,0,1$ | $0$ | $1,0$ | $1,0$ |
| 1 | $0,1,0$ | $0$ | $0,1$ | $0,1$ |
| 2 | $1,0,0$ | $0$ | $-1,0$ | $-1,-1$ |
| 3 | $0,0,0$ | $0$ | $0,-1$ | $1,0$ |

Tới nhịp thứ sáu các mũi tên vẫn độc lập, và chúng sinh ra bảy chiều. Nhịp thứ bảy thì trộn được từ các nhịp trước. Mặt số 4 ngủ suốt từ đầu đến cuối. Oliver bàn hay là xòe cả mười ngón gõ một lượt lên tám mặt số. Cũng thế thôi. Công thức $m$ làm rỗng mọi gói hàng, nên gõ kiểu gì thì muộn nhất là nhịp thứ bảy cũng trộn được từ các nhịp trước, và căn phòng không quá bảy chiều. Một cú gõ không bao giờ tới được nhiều chiều hơn bậc của $m$.

![Hình 6. Cú gõ vào mặt số 3, 5, 7 tới được bao nhiêu chiều sau từng nhịp. Đến bảy là hết.](figs/06-vi.svg)

Vậy là trả xong hai món nợ. Ở mục 7.2 và 7.3 ta đã tạm tin mà chưa có lý do. Một cú gõ đánh thức được cả cỗ máy khi và chỉ khi bậc của $m$ bằng số mặt số. Vì khi ấy chẳng còn gì cho các đa thức đứng trước $m$, danh sách chỉ có một đa thức, tấm biển là một ma trận đồng hành duy nhất, và gõ vào mặt số đầu của nó thì lần lượt các mặt số khác đều chạy. Số Tám cần thêm một cú gõ nữa, và gõ vào mặt số 4 là được.

## Sao lại gọi là hữu tỉ

Oliver nãy giờ vẫn chờ xem phân số ở đâu. Nhưng phân số chỉ có khi trên biển vốn đã có. "Hữu tỉ" ở đây nghĩa là làm việc với bốn món đồ nghề thôi: cộng, trừ, nhân, chia. Không lúc nào phải khai căn. Muốn dựng cầu thang ở Chương 6 thì phải biết những số làm cho $m$ bằng $0$, mà trong các số thực thì $x^2+1$ chẳng có số nào như vậy. Dạng hữu tỉ không hỏi tới những số ấy. Trên biển có phân số thì trong dạng này có thể có phân số, trên biển toàn số nguyên thì dạng này cũng toàn số nguyên.

Cái gì cũng có giá của nó. Nhìn một khối cỡ 7, ta không thấy ngay cỗ máy làm gì. Và như ở mục 7.3, việc dọn dẹp dành cho những con số chính xác, chứ không cho số đo được.

## Con đường đã đi

![Hình 7. Từ một ngăn kéo rỗng tới một tấm biển cho mỗi cỗ máy.](figs/07-vi.svg)

::: {.verse}
**Bốn món đồ nghề**

| Cộng, trừ, nhân với chia thôi
| Đồ nghề bốn món, bà ngồi đúc khuôn
| "Khai căn bà có làm luôn?"
| "Không căn, khuôn vẫn ra khuôn đàng hoàng"
:::

Thế là Số Tám có ngăn kéo riêng. Nhưng ở Chương 6, ta đã thấy trong máy có hai cầu thang, một cái ba bậc và một cái một bậc. Cái một bậc thì có thể là khối cỡ 1. Còn ba bậc kia trốn ở đâu trong khối cỡ 7, khi nhìn vào chỉ thấy toàn số $1$ và một cột cuối?

## Bí mật toán học

> Cho $A$ là ma trận cỡ $n\times n$ trên trường $F$, có các nhân tử bất biến $d_1,\dots,d_s$, cái trước là ước của cái sau.
>
> 1. **Dạng chuẩn hữu tỉ.** Trên $F$, $A$ đồng dạng với ma trận khối $R$ có các ma trận đồng hành $C(d_1),\dots,C(d_s)$ trên đường chéo, và không đồng dạng với ma trận nào khác có hình dạng này.
> 2. **Cách kiểm tra.** Hai ma trận cỡ $n\times n$ trên $F$ đồng dạng khi và chỉ khi chúng có cùng các nhân tử bất biến.
> 3. **Một cú gõ.** Với mọi vector $v$, không gian sinh bởi $v,Av,A^2v,\dots$ có số chiều không quá bậc của $m_A$, và có $v$ để đạt đúng bậc ấy. Có $v$ để không gian này là cả $F^n$ khi và chỉ khi $m_A=\chi_A$, tức là $s=1$.
>
> **Lý do của 1.** Dọn bảng $xI-A$ là thay các vector đơn vị bằng những vector sinh $w_1,\dots,w_n$ khác, mỗi vector chỉ còn một hệ thức $p_i(A)\,w_i=\mathbf 0$. Nếu $p_i=1$ thì $w_i=\mathbf 0$. Nếu $p_i=d_j$ thì $w_i,Aw_i,\dots$ độc lập cho đến bậc của $d_j$, và trong cơ sở này ta được khối $C(d_j)$.

Cách đọc các ký hiệu: "có hình dạng này" nghĩa là ghép từ các ma trận đồng hành mà đa thức trước là ước của đa thức sau. $C(p)$ có các số $1$ ngay dưới đường chéo, còn cột cuối là các hệ số của $p$ đổi dấu, từ hệ số tự do trở xuống. Ký hiệu $p_i(A)\,w_i$ là công thức $p_i$ áp vào cú gõ $w_i$, mỗi $x$ là một nhịp. Trong truyện, $s=2$, $d_1=x-2$ và $d_2=x^2-4x+4$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dạng hữu tỉ | Mỗi đa thức trên nhãn một khối | Dựng lại biển khi biển cũ đã mất |
| Danh sách bằng nhau | Khay bánh cưới và tấm sinh đôi | Biết hai tấm biển là một máy |
| Cú gõ thứ hai | Hai mặt phẳng cắt nhau theo đường thẳng | Chọn sao cho chỉ chung mỗi $\mathbf 0$ |
| Bậc của $m$ | Bảy trong tám mặt số | Biết một cú gõ đi được bao xa |
| Hữu tỉ | Bốn món đồ nghề, không khai căn | Chỉ dùng những số mình đang có |

## Thử nghĩ xem

1. Một máy có $3,3,5$ trên đường chéo, chỗ khác là $0$. Dọn như ở mục 7.3 thì được danh sách $1,\ x-3,\ (x-3)(x-5)$. Hãy viết dạng hữu tỉ của máy.
2. Trên nhãn ghi $x^2-1$. Máy có mấy mặt số, trên biển ghi gì? Một nhịp biến $(a,b)$ thành gì?
3. Một máy năm mặt số có $m$ bậc $4$. Có cú gõ nào tới được cả năm không?

::: {.answers}
**Lời giải.** 1. $(x-3)(x-5)=x^2-8x+15$. Vậy có một khối mang số $3$ và một khối có hai hàng $0,-15$ và $1,8$. 2. Hai mặt số. Cột cuối là $1,0$, nên hai hàng là $0,1$ và $1,0$. Một nhịp biến $(a,b)$ thành $(b,a)$, tức là đổi chỗ hai con số. 3. Không. Nhịp thứ tư đã trộn được từ các nhịp trước, nên cú gõ chỉ tới được nhiều nhất bốn chiều.
:::

## Ghi chú lịch sử

**Có dạng mà chưa có chữ ma trận.** Năm 1878, Georg Frobenius viết một bài báo về phép thế tuyến tính và dạng song tuyến tính. Trong đó ông chứng minh nhiều kết quả về thứ mà ngày nay ta gọi là ma trận chính tắc, tức là mỗi lớp ma trận chọn ra một đại diện. Ông cũng định nghĩa hạng ngay trong bài này. Vậy mà cả bài không có chữ ma trận. Có vẻ Frobenius chưa biết bài viết năm 1858 của Arthur Cayley về ma trận. Mãi đến năm 1896 ông mới biết, và từ đó ông dùng chữ này. Với vài trường hợp riêng, ông nhắc tên hai người đi trước là Weierstrass năm 1868 và Kronecker năm 1874. Ngăn kéo đã đủ, ngăn nào cũng có một tấm biển, chỉ thiếu mỗi cái tên ghi ngoài tủ.

*Nguồn: MacTutor History of Mathematics, "Matrices and determinants".*
