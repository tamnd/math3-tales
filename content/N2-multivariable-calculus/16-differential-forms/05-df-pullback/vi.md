---
title: Mang nó về mặt bàn
form: 2
quote: "Chúng tôi giao tận nhà mọi thứ, trừ phong cảnh. Muốn có phong cảnh thì mời quý khách tự đến."
by: "Một cửa hàng đồ gỗ dưới chân đèo"
---

Mẩu núi mà Oliver khiêng vào bếp giờ chỉ còn là một vũng nước.

Cậu chỉ muốn giúp. Trên tấm bản đồ của bà Sevlumma còn một góc trắng: một dải tuyết nằm vòng quanh tảng đá như chiếc nhẫn, bán kính trong là 1, bán kính ngoài là 2. Bà chưa nói được nó rộng bao nhiêu. Oliver nghĩ rằng muốn cộng một vật thì vật ấy phải nằm trên bàn, thế là cậu xách xô ra ngoài.

"Núi thì cứ để ở chỗ của núi," bà Sevlumma vừa lau sàn vừa nói. "Chỉ mang câu hỏi vào nhà thôi."

Bà đặt lên bàn một cái khay nướng bánh và lót vào đó một tờ giấy kẻ ô. Làm sao hỏi một cái khay phẳng về một thứ tròn? Và ai bảo đảm rằng câu trả lời đúng với ngoài kia?

## Khay vuông, đất tròn

Trên tờ giấy trong khay cũng có hai hướng, nhưng chúng mang nghĩa khác. Sang phải là khoảng cách $r$ tính từ giữa tảng đá, lên trên là góc $\theta$. Mỗi điểm của tờ giấy ứng với một chỗ trên núi, theo công thức của Chương 11:

$$\mathbf P(r;\theta)=(r\cos\theta;\ r\sin\theta).$$

Alice chọn điểm có $r=2$ và góc có $\cos\theta=0{,}6$, $\sin\theta=0{,}8$. Ngoài kia đó là chỗ $(1{,}2;\,1{,}6)$.

Bây giờ hãy bước một bước trên giấy, sang phải một đơn vị, tức là chỉ $r$ tăng. Ngoài kia đó là bước $(0{,}6;\,0{,}8)$, đi thẳng ra xa tảng đá. Còn một bước lên trên giấy, tức là chỉ góc tăng, thì ngoài kia là bước $(-1{,}6;\,1{,}2)$. Bước ấy theo tiếp tuyến của đường tròn và dài 2, vì ở khoảng cách 2, cứ mỗi đơn vị góc ta đi được 2 đơn vị đường. Các số này là độ dốc của hai công thức, theo $r$ và theo $\theta$: chúng là các cột của ma trận Jacobi ở Chương 5.

![Hình 1. Bên trái là tờ giấy trong khay, bên phải là ngọn núi. Hai bước trên giấy thành hai mũi tên ngoài kia, mũi tên xanh tiếp xúc với đường tròn.](figs/01-vi.svg)

Ngoài kia có hai kẻ nuốt bước là $dx$ và $dy$. Chúng chỉ ăn những bước đi trên núi. Vậy Alice gửi cho chúng các bước của mình, và chúng gửi số trở về.

| Bước trên giấy | Bước trên núi | $dx$ đáp | $dy$ đáp |
|---|---|---:|---:|
| $(1;0)$ | $(0{,}6;\,0{,}8)$ | $0{,}6$ | $0{,}8$ |
| $(0;1)$ | $(-1{,}6;\,1{,}2)$ | $-1{,}6$ | $1{,}2$ |

Ai ngồi ở bàn thì không hề thấy quãng đường đi và về ấy. Với người đó, trên giấy có một thứ nuốt một bước trên giấy rồi cho ra một số: thứ nhất là $0{,}6\,dr-1{,}6\,d\theta$, thứ hai là $0{,}8\,dr+1{,}2\,d\theta$. Giáo sư Abel đang vắt giẻ lau, ông cho hai bạn biết tên gọi. Dạng ở trên giấy là **kéo lùi** (*pullback*) của dạng ngoài kia, ký hiệu là $\mathbf P^*dx$. Dấu sao nói rằng: gửi bước đi ra, mang con số về.

::: {.verse}
**Chỗ cho ngọn núi**

| Cửa nhà chỉ rộng một gang,
| Núi kia đành đứng ngoài hàng rào thôi.
| Trên tờ giấy trắng tinh khôi,
| Riêng câu hỏi nhỏ được mời vào trong.
|
| Trên khay một bước thong dong,
| Gửi lên sườn dốc gió lồng trắng phau.
| Kẻ ăn ngồi đợi đã lâu,
| Nuốt xong, gửi số về mau dưới nhà.
:::

## Chữ r từ đâu ra

Muốn biết độ rộng của dải tuyết thì cần $dx\wedge dy$. Cả hai phần đều đã nằm trên giấy, nên chỉ cần mở ngoặc như trong Truyện 16.3:

$$(0{,}6\,dr-1{,}6\,d\theta)\wedge(0{,}8\,dr+1{,}2\,d\theta)=(0{,}72+1{,}28)\,dr\wedge d\theta=2\,dr\wedge d\theta.$$

Kết quả là 2, mà $r$ cũng bằng 2. Với chữ thay cho số, mọi việc diễn ra y như vậy. Từ $x=r\cos\theta$ suy ra $dx=\cos\theta\,dr-r\sin\theta\,d\theta$, từ $y=r\sin\theta$ suy ra $dy=\sin\theta\,dr+r\cos\theta\,d\theta$, và tích ngoài là

$$dx\wedge dy=r(\cos^2\theta+\sin^2\theta)\,dr\wedge d\theta=r\,dr\wedge d\theta.$$

Ở Chương 11, ta phải ngắm từng mẩu nhỏ của vành khuyên mới tìm ra thừa số $r$. Ở đây nó tự rơi ra từ các dấu ngoặc. Alice vẫn làm phép thử. Một ô vuông nhỏ trên giấy, cạnh $0{,}1$ tại $r=2$, ngoài kia là một mẩu vành khuyên có diện tích $\frac12(2{,}1^2-2^2)\cdot0{,}1=0{,}0205$. Dạng vi phân cho $2\cdot0{,}01=0{,}02$, và ô càng nhỏ thì hai số càng sát nhau.

Giờ đến dải tuyết. Trên giấy nó là một hình chữ nhật, $r$ từ 1 đến 2 và $\theta$ từ 0 đến $2\pi$, diện tích trên giấy khoảng $6{,}28$. Nhưng với mỗi ô nhỏ ta không được cộng số 1, mà phải cộng $r$:

$$\int_0^{2\pi}\int_1^2 r\,dr\,d\theta=2\pi\cdot\tfrac32=3\pi\approx9{,}42.$$

![Hình 2. Dải tuyết trên giấy và ngoài kia. Ô nhỏ nằm càng xa tảng đá thì mẩu vành khuyên của nó càng lớn.](figs/02-vi.svg)

## Cùng con đường, chiếc đồng hồ khác

Một con đường cũng mang về được. Khi ấy cái khay chỉ còn là một cây thước, và trên thước ghi thời gian. Con đường $(t;t^2)$ với dạng $y\,dx+x\,dy$ đã gặp ở Truyện 16.2, và trên thước dạng ấy là $3t^2dt$. Nếu có người đi cùng con đường theo một chiếc đồng hồ khác, lúc đầu chậm rồi nhanh dần thì sao? Gọi thời gian của người ấy là $s$, với $t=s^2$. Người ấy ở chỗ $(s^2;s^4)$, và với $dx=2s\,ds$, $dy=4s^3ds$ thì dạng trên thước của người ấy là $s^4\cdot2s\,ds+s^2\cdot4s^3\,ds=6s^5\,ds$.

| Đồng hồ | Lúc nửa thời gian thì ở đâu | Dạng trên thước | Tổng từ 0 đến 1 |
|---|---|---|---:|
| $t$ | $(0{,}5;\,0{,}25)$ | $3t^2\,dt$ | $1$ |
| $s$, với $t=s^2$ | $(0{,}25;\,0{,}0625)$ | $6s^5\,ds$ | $1$ |

![Hình 3. Cùng một con đường với các chấm của hai chiếc đồng hồ, mỗi chiếc mười chấm. Khoảng cách giữa các chấm khác nhau, tổng thì như nhau.](figs/03-vi.svg)

Kết quả phải như thế. Viết $t=s^2$ và $dt=2s\,ds$ vào $3t^2dt$, ta được $3s^4\cdot2s\,ds=6s^5ds$. Đó là quy tắc đổi biến của tập N1, thứ mà ở trường người ta học như một mẹo tính. Ở đây nó nói rằng: kéo lùi dạng từ con đường về thước $t$ rồi từ thước $t$ về thước $s$, hay kéo lùi một lần thẳng về thước $s$, kết quả như nhau.

## Tấm bản đồ kính

Để thử lần cuối, bà Sevlumma lấy tấm bản đồ bà vẽ trên kính, để có thể áp lên tờ giấy. Oliver áp nó lên, và dải tuyết ra $-3\pi$.

Cậu áp lại, rồi tính lại. Vẫn ra $-3\pi$, cứ như tuyết trên đó còn ít hơn cả không có. Đúng lúc đó Euclid đi ngang qua tấm kính, và dấu chân mèo hiện ra ở mặt bên kia: tấm kính đang nằm úp.

Khi lật úp, đông thành tây, nên ánh xạ là $(x;y)\mapsto(-x;y)$, và $dx$ thành $-dx$. Vì thế $dx\wedge dy$ thành $-dx\wedge dy$.

![Hình 4. Tấm bản đồ kính nhìn từ mặt trước và từ mặt sau. Mũi tên vòng quay ngược chiều kim đồng hồ ở bên trái và thuận chiều kim đồng hồ ở bên phải.](figs/04-vi.svg)

Ở Chương 11, định thức đứng giữa hai dấu giá trị tuyệt đối, và chúng vứt dấu trừ ấy đi. Dạng vi phân thì giữ nó lại. Nói chung, lấy một tờ giấy phẳng có hai hướng gọi là $u$ và $v$, và một ánh xạ bất kỳ từ tờ giấy vào vùng đất có hai hướng $x$ và $y$. Khi ấy $dx\wedge dy$ trở thành định thức của ma trận Jacobi nhân với $du\wedge dv$, không có dấu giá trị tuyệt đối. Vậy phải nói trước mặt nào của tấm bản đồ nằm ngửa. Nếu định thức dương ở mọi nơi, và không có hai điểm nào của tờ giấy rơi vào cùng một chỗ, thì tổng trên giấy là tổng ngoài kia. Nếu định thức âm ở mọi nơi, ta được số đối.

## Xay trước hay mang về trước?

Còn một điều nữa phải chắc chắn. Cỗ máy của Truyện 16.4, chiếc cối xay, đứng trong bếp. Xay ở ngoài kia rồi mang bột về, hay mang hạt về rồi xay ở đây, hai cách có khác nhau không?

Alice thử với độ cao $x^2y$ tại đúng chỗ lúc nãy, $r=2$. *Xay trước:* ta được $2xy\,dx+x^2\,dy$, tại $(1{,}2;\,1{,}6)$ là $3{,}84\,dx+1{,}44\,dy$. Mang về, nó thành $3{,}84\,(0{,}6\,dr-1{,}6\,d\theta)+1{,}44\,(0{,}8\,dr+1{,}2\,d\theta)$, tức là $3{,}456\,dr-4{,}416\,d\theta$. *Mang về trước:* độ cao là $r^3\cos^2\theta\sin\theta$. Độ dốc theo $r$ của nó là $3r^2\cos^2\theta\sin\theta=3{,}456$, độ dốc theo $\theta$ là $r^3(\cos^3\theta-2\cos\theta\sin^2\theta)=-4{,}416$.

![Hình 5. Hai lối đi từ độ cao trên núi đến các độ dốc trên giấy. Cả hai dừng ở cùng một dạng, và ô cuối ghi dạng ấy tại chỗ có r = 2 và cos θ = 0,6.](figs/05-vi.svg)

Với một độ cao, đó là quy tắc dây chuyền của Chương 5. Chính $x$ và $y$ cũng là độ cao. Vì vậy khi mang về, $dx$ thành $d(r\cos\theta)$ và $dy$ thành $d(r\sin\theta)$.

Với một dạng đã nuốt sẵn một bước, Alice lấy $x\,dy$. *Xay trước:* ta được $dx\wedge dy$, mang về thành

$$d(r\cos\theta)\wedge d(r\sin\theta).$$

*Mang về trước:* ta được $r\cos\theta\;d(r\sin\theta)$, một độ cao nhân với một dạng. Theo quy tắc tích ở Truyện 16.4, cối xay cho ra hai phần:

$$d(r\cos\theta)\wedge d(r\sin\theta)+r\cos\theta\;d\,d(r\sin\theta).$$

Ở phần thứ hai có thứ bị xay hai lần, nên phần ấy bằng 0. Phần thứ nhất đúng là kết quả lúc trước, và mở ngoặc ra thì được $r\,dr\wedge d\theta$. Mọi dạng khác đều là tổng của những phần như vậy, đứng trước là một độ cao, đứng sau là vài chữ $dx$ và $dy$. Trong mỗi phần chỉ độ cao đứng trước bị xay, còn lại đều cho 0. Vậy hai thứ tự lúc nào cũng cho cùng kết quả.

## Con đường đã đi

![Hình 6. Từ những bước trên giấy đến tổng ngoài kia.](figs/06-vi.svg)

Góc trắng cuối cùng đã có con số của nó, $9{,}42$, và vũng nước đã khô. Bà Sevlumma ghi cách làm vào mép tờ giấy kẻ ô:

::: {.verse}
**Cách mang về nhà**

| Chữ nào ở núi về đây,
| Thay bằng chữ của chiếc khay trên bàn.
| Mở ra từng ngoặc gọn gàng,
| Tự nhiên bán kính theo hàng hiện ra.
|
| Đi nhanh, đi chậm đường xa,
| Tổng trên đường ấy vẫn là thế thôi.
| Bản đồ lỡ úp mặt rồi
| Là trong tổng ấy đổi ngôi cộng trừ.
:::

Đã quá nửa đêm. Con đường thì mang về thước được, vành khuyên thì mang về khay được, và mảnh cong nào có ánh xạ từ giấy phẳng thì cũng vậy. Chỉ còn lại một câu hỏi, và nó hỏi về những vật thẳng. Làm sao chứng minh câu trên mảnh nhãn cho một hình vuông phẳng, hay cho một khối lập phương?

## Bí mật toán học

> **Kéo lùi:** cho $\boldsymbol\varphi=(\varphi_1;\dots;\varphi_n)$ là ánh xạ trơn từ $U\subseteq\mathbb R^m$ vào $V\subseteq\mathbb R^n$. Với $\omega=\sum_I a_I\,dy_I$ trên $V$, ta đặt $\boldsymbol\varphi^*\omega=\sum_I a_I(\boldsymbol\varphi(\mathbf x))\,d\varphi_{i_1}\wedge\dots\wedge d\varphi_{i_k}$.
>
> **Ý nghĩa:** với các bước $\mathbf v_1,\dots,\mathbf v_k$ tại $\mathbf x$, dạng $\boldsymbol\varphi^*\omega$ cho đúng con số mà $\omega$ cho tại $\boldsymbol\varphi(\mathbf x)$ với các bước $D\boldsymbol\varphi(\mathbf x)\,\mathbf v_1$ đến $D\boldsymbol\varphi(\mathbf x)\,\mathbf v_k$.
>
> **Bản đồ tròn:** $\mathbf P^*(dx\wedge dy)=r\,dr\wedge d\theta$.
>
> **Hai quy tắc:** $\boldsymbol\varphi^*(\alpha\wedge\beta)=\boldsymbol\varphi^*\alpha\wedge\boldsymbol\varphi^*\beta$ và $\boldsymbol\varphi^*(d\omega)=d(\boldsymbol\varphi^*\omega)$.
>
> **Đổi biến:** nếu $m=n$, $\boldsymbol\varphi$ trơn, là đơn ánh, có ánh xạ ngược cũng trơn, và $\det D\boldsymbol\varphi>0$ ở mọi nơi, thì $\displaystyle\int_{\boldsymbol\varphi(K)}\omega=\int_K\boldsymbol\varphi^*\omega$ với mỗi miền $K$ trên giấy, chẳng hạn một hộp đóng, và với mọi $n$-dạng liên tục $\omega$. Nếu $\det D\boldsymbol\varphi<0$ ở mọi nơi thì vế phải có thêm dấu trừ.

Trơn nghĩa là có thể lấy đạo hàm bao nhiêu lần tùy ý. Đơn ánh nghĩa là không có hai điểm nào rơi vào cùng một chỗ. Chữ $D$ trong $D\boldsymbol\varphi(\mathbf x)$ chỉ ma trận Jacobi, ma trận ấy biến một bước trên giấy thành một bước ngoài kia. Tích phân của $g\,dx_1\wedge\dots\wedge dx_n$ trên một miền là tích phân thông thường của $g$ ở Chương 10, miễn là các hướng đứng đúng thứ tự này. Dòng cuối đúng với mọi ánh xạ như vậy, đó là định lý của Chương 11. Ở dải tuyết, hai cạnh $\theta=0$ và $\theta=2\pi$ ngoài kia nằm trên cùng một đoạn thẳng. Chẳng hại gì, vì đoạn thẳng không có diện tích.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Kéo lùi | Câu hỏi vào nhà, núi ở lại bên ngoài | Tính trên giấy phẳng |
| Bước đi ra | Gửi bước đi, con số quay về | Biết $\boldsymbol\varphi^*\omega$ cho số nào |
| $r\,dr\wedge d\theta$ | Dấu ngoặc mở ra chữ $r$ | Cộng trên vùng đất tròn |
| Đồng hồ khác | Cùng con đường, các chấm khác | Biết tốc độ không làm đổi tổng |
| Không có giá trị tuyệt đối | Tấm bản đồ kính nằm úp | Giữ dấu của mặt |
| Cối xay và khay | Hai thứ tự, cùng một thứ bột | Chọn lối dễ hơn |

## Thử nghĩ xem

1. Hãy kéo lùi $x\,dy$ bằng ánh xạ $(u;v)\mapsto(u^2;uv)$.
2. Hãy kéo lùi $dx\wedge dy$ bằng ánh xạ $(u;v)\mapsto(u+v;u-v)$. Tấm bản đồ này nằm ngửa hay nằm úp?
3. Gấp dải $-1\le u\le1$, $0\le v\le1$ bằng $(u;v)\mapsto(u^2;v)$. Trên giấy $dx\wedge dy$ là gì, và tổng của nó bằng bao nhiêu? Vì sao đó không phải là diện tích ngoài kia?

::: {.answers}
**Lời giải.** 1. $x$ thành $u^2$, còn $dy$ thành $v\,du+u\,dv$. Tất cả là $u^2v\,du+u^3\,dv$. 2. $(du+dv)\wedge(du-dv)=-du\wedge dv+dv\wedge du=-2\,du\wedge dv$. Nó nằm úp, và nó làm diện tích lớn gấp đôi. 3. Ta được $2u\,du\wedge dv$, và tổng bằng 0, vì nửa trái cho $-1$ còn nửa phải cho $+1$. Ngoài kia là hình vuông từ 0 đến 1 với diện tích 1. Tờ giấy phủ nó hai lần, trong đó một lần nằm úp, nên ánh xạ không phải là đơn ánh.
:::

## Ghi chú lịch sử

**Người giỏi nhất nước Đức.** Trong một công trình năm 1814 và 1815, Johann Friedrich Pfaff tìm những dáng đơn giản mà các biểu thức kiểu $a_1\,dx_1+\dots+a_n\,dx_n$ có thể được đưa về bằng cách đổi biến. Sau ông, việc này còn được tiếp tục rất lâu. Gauss từng nghe ông giảng, thậm chí từng ở trọ trong nhà ông. Hans Samelson kể về một nhà toán học Pháp được hỏi ai là nhà toán học giỏi nhất nước Đức, và người ấy trả lời: Pfaff. Hỏi thế còn Gauss, người ấy đáp rằng Gauss là nhà toán học giỏi nhất cả châu Âu.

*Nguồn: H. Samelson, "Differential Forms, the Early Days; or the Stories of Deahna's Theorem and of Volterra's Theorem", The American Mathematical Monthly 108 (2001), trang 522 đến 530; J. J. O'Connor và E. F. Robertson, "Johann Friedrich Pfaff", MacTutor History of Mathematics.*
