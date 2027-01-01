---
title: Tấm biển hai khối
form: 2
quote: "Bánh thì cháy rồi, nhưng công thức vẫn còn đây. Khách của tôi bảo hai thứ không giống nhau lắm."
by: "Một chủ nhà, trước tám vị khách đang đói"
---

"Đi đám cưới rồi", bà thợ khuôn nói và kéo ngăn số mười bốn ra cho hai bạn xem. Có ai bên xưởng đúc đã mượn tấm biển đồng làm khay bưng bánh. Đấy là thứ Bảy. Hôm nay đã thứ Ba, và cỗ máy cần tấm biển ấy đang đứng im. Trong ngăn chỉ còn một chiếc khăn giấy viền bạc. Ngoài ngăn thì tấm nhãn vẫn nguyên, nét chữ của bà ngay ngắn: $x-2,\ \ x^2-4x+4$. Oliver đòi sang xưởng đúc lục tìm. Alice thì đọc lại tấm nhãn lần nữa.

Mất tấm biển, chỉ còn cái nhãn, liệu có dựng lại được cỗ máy không?

## Nhãn kể được những gì

Từ mục 7.4, mỗi ngăn kéo đều có một tấm nhãn. Trên đó là danh sách nhân tử bất biến của cỗ máy, tức là những đa thức còn lại sau khi dọn bảng $xI-A$. Đa thức trước là ước của đa thức sau. Ở đây đa thức thứ hai là $x^2-4x+4=(x-2)^2$, đúng là bội của $x-2$. Một tấm nhãn như thế kể được bao nhiêu chuyện?

| Trên nhãn ghi | Cỗ máy thế nào |
|---|---|
| Hai đa thức | Một cú gõ chưa đủ, hai cú thì đủ |
| Bậc $1$ và bậc $2$ | $1+2=3$ mặt số |
| Đa thức cuối $x^2-4x+4$ | Công thức này làm rỗng mọi gói hàng |
| Tích $(x-2)^3$ | Đa thức đặc trưng |

Kể vậy cũng khá, Oliver nhận xét, nhưng chín con số trên tấm biển thì nhãn không nhắc. Có khi cả trăm tấm biển khác nhau cùng mang nhãn này, biết tấm nào mà đoán?

Chẳng cần đoán. Chỉ cần một tấm biển mang đúng nhãn này, miễn là mọi tấm mang nhãn này đều là cùng một cỗ máy. Việc đầu thì một loáng là xong.

![Hình 1. Ngăn kéo số mười bốn hôm thứ Ba. Biển đã đi vắng, nhãn vẫn còn.](figs/01-vi.svg)

## Dựng biển từ nhãn

Ở mục 7.2 có một loại biển viết ra được ngay, khỏi phải tính: ma trận đồng hành. Công thức nằm ở cột cuối với dấu đổi ngược, ngay dưới đường chéo là các số $1$, chỗ còn lại là $0$. Với $x-2$, đó là tấm biển chỉ có một con số $2$. Với $x^2-4x+4$, cột cuối là $-4$ và $4$. Alice đặt hai tấm vào chung một khung, tấm nào có mặt số của tấm ấy, rồi điền $0$ vào chỗ trống:

$$R=\begin{pmatrix}2&0&0\\0&0&-4\\0&1&4\end{pmatrix}$$

Mặt số 1 là một cỗ máy riêng, chỉ biết nhân đôi. Mặt số 2 và 3 là cỗ máy thứ hai. Hai máy chẳng nghe thấy gì của nhau. Oliver lắp tấm biển mới vào cỗ máy trên bàn thợ rồi đẩy một cái. Máy chạy.

![Hình 2. Từ nhãn tới biển. Mỗi đa thức trên nhãn thành một khối, bậc của đa thức là cỡ của khối.](figs/02-vi.svg)

Tấm biển ghép từ những khối như thế, mỗi đa thức trong danh sách góp một ma trận đồng hành, được gọi là **dạng chuẩn hữu tỉ**. Từ đây ta gọi tắt là dạng hữu tỉ.

::: {.verse}
**Cái khay bánh cưới**

| Biển đi ăn cưới chưa về
| Ngoài ngăn tấm nhãn còn kề một bên
| Đọc từng công thức ghi trên
| Dựng từng khối một, đặt liền cạnh nhau
|
| Ô này chuyển xuống ô sau
| Cột sau đổi dấu, máy đâu khác gì
:::

## Tấm biển trở về

Buổi trưa, một chú bé bên xưởng đúc đem trả tấm biển cũ. Ở góc còn dính tí kem bơ. Bà thợ khuôn lau sạch rồi đặt hai tấm cạnh nhau.

$$A=\begin{pmatrix}2&1&0\\0&2&0\\0&0&2\end{pmatrix}\qquad R=\begin{pmatrix}2&0&0\\0&0&-4\\0&1&4\end{pmatrix}$$

Thế là dựng sai rồi, Oliver kêu. Có hàng nào giống hàng nào đâu.

Nhưng các con số trên biển còn tùy vào cách chọn mặt số. Alice thử tìm những mặt số khác cho cỗ máy cũ, sao cho đọc trên đó thì ra đúng các số của $R$. Với khối cỡ 2, phải chọn cú gõ mà $x-2$ không đưa về $\mathbf 0$. Công thức $x-2$ biến $(a,b,c)$ thành $(b,0,0)$, vậy mũi tên nào có $b\neq0$ cũng dùng được. Cô chọn $v=(0,1,0)$. Sau một nhịp ta có $(1,2,0)$, sau hai nhịp có $(4,4,0)$, mà mũi tên này là tổ hợp của hai mũi tên trước:

$$(4,4,0)=-4\,(0,1,0)+4\,(1,2,0)$$

Kia rồi, $-4$ và $4$. Với khối cỡ 1 thì ngược lại, phải chọn cú gõ mà $x-2$ đưa về $\mathbf 0$, và cú gõ ấy phải nằm ngoài căn phòng của $v$. Mũi tên $w=(0,0,1)$ là một cú gõ như thế: một nhịp biến $w$ thành $(0,0,2)$. Vậy lấy $w$, $v$ và $v$ sau một nhịp làm ba mặt số mới thì cỗ máy cũ hiện ra đúng tấm biển $R$. Ba mũi tên này độc lập, và chúng chính là chiếc chìa nối hai tấm biển. Cái khay bánh cưới và tấm biển dựng từ nhãn là một cỗ máy.

![Hình 3. Hai cú gõ. Một cú trở lại ngay trên đường thẳng của mình, cú kia cần tới hai mặt số.](figs/03-vi.svg)

Cú gõ thứ hai có cần chọn kỹ đến thế không? Oliver thử $(0,1,1)$. Nhịp sau cho $(1,2,2)$, vậy cú này cũng lấp đầy một mặt phẳng. Nhưng $(1,2,2)-2\,(0,1,1)=(1,0,0)$, mà mũi tên này cũng nằm trong căn phòng của $v$, vì $(1,2,0)-2\,(0,1,0)=(1,0,0)$. Hai mặt phẳng cắt nhau theo một đường thẳng. Ghép hai phòng ấy lại thì đường thẳng chung bị đếm hai lần, và máy ba mặt số bỗng có bốn, thừa một. Căn phòng thứ hai chỉ được chung với căn phòng thứ nhất mỗi vector $\mathbf 0$.

![Hình 4. Một cú gõ thứ hai chọn khéo và một cú chọn vụng. Căn phòng của w rời ngay mặt phẳng của v. Căn phòng của cú gõ (0, 1, 1) thì chung với mặt phẳng ấy đường thẳng của (1, 0, 0).](figs/04-vi.svg)

## Vì sao lần nào cũng được

Đó mới là một cỗ máy. Muốn nói về các máy khác, ta trở lại cái bảng ở mục 7.3. Các cột của $xI-A$ cho ta mọi đơn rỗng. Dọn dẹp thì đơn và cú gõ đổi theo, nhưng không đơn nào thất lạc. Dọn xong thì mỗi cột chỉ còn nhắc tới một cú gõ. Với cái khay bánh, ta đọc được thế này:

| Trên đường chéo | Đọc như một đơn hàng | Cú gõ ấy còn lại gì |
|---|---|---|
| $1$ | Một lần cú gõ thứ nhất là $\mathbf 0$ | Không mặt số nào |
| $x-2$ | $x-2$ làm rỗng cú gõ thứ hai | Căn phòng một mặt số |
| $(x-2)^2$ | $(x-2)^2$ làm rỗng cú gõ thứ ba, ngắn hơn thì không được | Căn phòng hai mặt số |

Có mũi tên nào nằm cả trong phòng của cú gõ 2 lẫn phòng của cú gõ 3 không? Nếu có thì một công thức $p$ cho cú gõ 2 và một công thức $q$ cho cú gõ 3 giao cùng một gói hàng. Vậy đơn gồm $p$ cho cú gõ 2 và $-q$ cho cú gõ 3 là đơn rỗng. Mà đơn rỗng nào cũng ghép được từ các cột đã dọn. Vậy $p$ là bội của $x-2$, tức là riêng $p$ đã chẳng giao gì. Mũi tên ấy chính là $\mathbf 0$.

Các căn phòng chỉ chung nhau mỗi $\mathbf 0$, còn trong từng phòng thì các nhịp của cú gõ làm mặt số. Đọc trên những mặt số ấy, mỗi khối là một ma trận đồng hành. Thế là trên trường nào cũng vậy, cỗ máy nào cũng có dạng hữu tỉ.

Và chỉ có một. Thử dọn $xI-C$ với $C$ là khối cỡ 2. Cộng $x$ lần hàng 2 vào hàng 1, rồi để số $-1$ dọn nốt:

$$\begin{pmatrix}x&4\\-1&x-4\end{pmatrix}\to\begin{pmatrix}0&x^2-4x+4\\-1&x-4\end{pmatrix}\to\begin{pmatrix}0&x^2-4x+4\\-1&0\end{pmatrix}$$

Còn lại $1$ và đúng công thức của khối. Khối lớn hơn cũng vậy, nên tấm biển ghép từ các khối có đúng danh sách đã dùng để ghép. Danh sách khác tức là nhãn khác, mà theo mục 7.4 thì khác nhãn là khác máy.

Câu hỏi Alice ghi ở mặt sau tờ phiếu vậy là có lời đáp. Hai tấm biển chung một danh sách thì dựng ra cùng một tấm $R$. Tấm thứ nhất với $R$ là một máy, tấm thứ hai với $R$ cũng thế. Vậy hai tấm là một máy.

## Ngăn kéo cho Số Tám

Số Tám là cỗ máy lớn ở đáy Xưởng Tối. Máy có tám mặt số. Sau một nhịp, $(a_1,\dots,a_8)$ thành

$$(a_2,\ a_3,\ 0,\ \ 0,\ \ -a_6,\ a_5,\ \ -a_8,\ a_7-a_8).$$

Hai đa thức của máy thì ta đã có từ Chương 5:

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

Tới nhịp thứ sáu các mũi tên vẫn độc lập, và chúng sinh ra bảy chiều. Nhịp thứ bảy là tổ hợp của các nhịp trước. Mặt số 4 từ đầu đến cuối vẫn là $0$. Oliver bàn hay là gõ một lượt lên cả tám mặt số. Cũng thế thôi. Công thức $m$ làm rỗng mọi gói hàng, nên gõ kiểu gì thì muộn nhất là nhịp thứ bảy cũng thành tổ hợp của các nhịp trước, và căn phòng không quá bảy chiều. Một cú gõ không bao giờ tới được nhiều chiều hơn bậc của $m$.

![Hình 6. Cú gõ vào mặt số 3, 5, 7 tới được bao nhiêu chiều sau từng nhịp. Đến bảy là hết.](figs/06-vi.svg)

Vậy là trả xong món nợ ở mục 7.2 và 7.3, nơi ta tạm tin mà chưa có lý do. Một cú gõ đánh thức được cả cỗ máy khi và chỉ khi bậc của $m$ bằng số mặt số. Nếu bậc nhỏ hơn, không cú gõ nào tới được mọi mặt số. Nếu bằng nhau, chẳng còn gì cho các đa thức đứng trước $m$, và danh sách chỉ có một đa thức. Khi ấy dạng hữu tỉ là một ma trận đồng hành duy nhất. Gõ vào mặt số đầu thì lần lượt các mặt số khác đều chạy. Số Tám cần thêm một cú gõ nữa, và gõ vào mặt số 4 là được.

## Sao lại gọi là hữu tỉ

Oliver nãy giờ vẫn chờ xem phân số ở đâu. "Hữu tỉ" ở đây nghĩa là chỉ dùng bốn món đồ nghề: cộng, trừ, nhân, chia. Không lúc nào phải khai căn. Muốn dựng cầu thang ở Chương 6 thì phải biết những số làm cho $m$ bằng $0$, mà trong các số thực thì $x^2+1$ chẳng có số nào như vậy. Dạng hữu tỉ không hỏi tới những số ấy. Dạng này tính ra từ các số trên biển bằng bốn món đồ nghề. Trên biển là phân số thì chẳng khi nào cần tới số nào khác ngoài phân số.

Cái gì cũng có giá của nó. Nhìn một khối cỡ 7, ta không thấy ngay cỗ máy làm gì. Và như ở mục 7.3, việc dọn dẹp chỉ dành cho những con số chính xác.

## Con đường đã đi

![Hình 7. Từ một ngăn kéo rỗng tới một tấm biển cho mỗi cỗ máy.](figs/07-vi.svg)

::: {.verse}
**Bốn món đồ nghề**

| Cộng, trừ, rồi tới nhân, chia
| Đồ nghề bốn món, bà chìa ra xem
| "Khai căn bà có mang kèm?"
| "Không căn, từng khối vẫn êm vào hàng"
:::

Thế là Số Tám có ngăn kéo riêng. Nhưng ở Chương 6, ta đã thấy trong máy có hai cầu thang, một cái ba nấc và một cái một nấc. Cái một nấc thì có thể là khối cỡ 1. Còn ba nấc kia trốn ở đâu trong khối cỡ 7, khi nhìn vào chỉ thấy toàn số $1$ và một cột cuối?

## Bí mật toán học

> Cho $A$ là ma trận cỡ $n\times n$ trên trường $F$, có các nhân tử bất biến $d_1,\dots,d_s$, cái trước là ước của cái sau.
>
> 1. **Dạng chuẩn hữu tỉ.** Trên $F$, $A$ đồng dạng với ma trận khối $R$ có các ma trận đồng hành $C(d_1),\dots,C(d_s)$ trên đường chéo, và không đồng dạng với ma trận nào khác có hình dạng này.
> 2. **Cách kiểm tra.** Hai ma trận cỡ $n\times n$ trên $F$ đồng dạng khi và chỉ khi chúng có cùng các nhân tử bất biến.
> 3. **Một cú gõ.** Với mọi vector $v$, không gian sinh bởi $v,Av,A^2v,\dots$ có số chiều không quá bậc của $m_A$, và có $v$ để đạt đúng bậc ấy. Có $v$ để không gian này là cả $F^n$ khi và chỉ khi $m_A=\chi_A$, tức là $s=1$.
>
> **Lý do của 1.** Dọn bảng $xI-A$ là thay các vector đơn vị bằng những vector sinh $w_1,\dots,w_n$ khác, mỗi vector chỉ còn một hệ thức $p_i(A)\,w_i=\mathbf 0$. Nếu $p_i=1$ thì $w_i=\mathbf 0$. Nếu $p_i=d_j$ thì trong dãy $w_i,Aw_i,A^2w_i,\dots$, lấy từ đầu cho đủ số vector bằng bậc của $d_j$, ta được các vector độc lập, và trong cơ sở này ta có khối $C(d_j)$.

Cách đọc các ký hiệu: "có hình dạng này" nghĩa là ghép từ các ma trận đồng hành mà đa thức trước là ước của đa thức sau. $C(p)$ có các số $1$ ngay dưới đường chéo, còn cột cuối là các hệ số của $p$ đổi dấu, từ hằng số trở xuống. Ký hiệu $p_i(A)\,w_i$ là công thức $p_i$ áp vào cú gõ $w_i$, mỗi $x$ là một nhịp. Trong truyện, $s=2$, $d_1=x-2$ và $d_2=x^2-4x+4$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dạng hữu tỉ | Mỗi đa thức trên nhãn một khối | Dựng lại biển khi biển cũ đã mất |
| Danh sách giống nhau | Khay bánh cưới và tấm sinh đôi | Biết hai tấm biển là một máy |
| Cú gõ thứ hai | Hai mặt phẳng cắt nhau theo đường thẳng | Chọn sao cho chỉ chung mỗi $\mathbf 0$ |
| Bậc của $m$ | Bảy trong tám mặt số | Biết một cú gõ đi được bao xa |
| Hữu tỉ | Bốn món đồ nghề, không khai căn | Chỉ dùng những số mình đang có |

## Thử nghĩ xem

1. Một máy có $3,3,5$ trên đường chéo, chỗ khác là $0$. Dọn như ở mục 7.3 thì được danh sách $1,\ x-3,\ (x-3)(x-5)$. Hãy viết dạng hữu tỉ của máy.
2. Trên nhãn ghi $x^2-1$. Máy có mấy mặt số, trên biển ghi gì? Một nhịp biến $(a,b)$ thành gì?
3. Một máy năm mặt số có $m$ bậc $4$. Có cú gõ nào tới được cả năm không?

::: {.answers}
**Lời giải.** 1. $(x-3)(x-5)=x^2-8x+15$. Vậy có một khối mang số $3$ và một khối có hai hàng $0,-15$ và $1,8$. 2. Hai mặt số. Cột cuối là $1,0$, nên hai hàng là $0,1$ và $1,0$. Một nhịp biến $(a,b)$ thành $(b,a)$, tức là đổi chỗ hai con số. 3. Không. Nhịp thứ tư đã là tổ hợp của các nhịp trước, nên cú gõ chỉ tới được nhiều nhất bốn chiều.
:::

## Ghi chú lịch sử

**Có dạng mà chưa có chữ ma trận.** Năm 1878, Georg Frobenius viết một bài báo về phép thế tuyến tính và dạng song tuyến tính. Trong đó ông chứng minh nhiều kết quả về thứ mà ngày nay ta gọi là ma trận chính tắc, tức là mỗi lớp ma trận chọn ra một đại diện. Ông cũng định nghĩa hạng ngay trong bài này. Vậy mà cả bài không có chữ ma trận. Có vẻ Frobenius chưa biết bài viết năm 1858 của Arthur Cayley về ma trận. Mãi đến năm 1896 ông mới biết, và từ đó ông dùng chữ này. Với vài trường hợp riêng, ông nhắc tên hai người đi trước là Weierstrass năm 1868 và Kronecker năm 1874.

*Nguồn: MacTutor History of Mathematics, "Matrices and determinants".*
