---
title: Mái vòm giá ba xu
form: 2
quote: "Tôi khuyên quý khách đừng dùng góc vuông. Ai dùng góc vuông thì chẳng bao giờ phải mua lại một con số."
by: "Người nhận điện, tính tiền theo từng con số"
---

Đánh điện cho bác thợ đồ chơi thì mỗi con số mất một xu, mà một mái nhà thì có biết bao nhiêu là con số. Bác Henry nghiệm ra điều ấy vào đúng tuần đài thiên văn tròn ba mươi tuổi. Bác muốn có một mô hình bằng gỗ nho nhỏ để bày trong tiệc mừng, nhưng người thợ duy nhất bác tin tay nghề lại ở tận cuối đường dây thép. Mô hình phải giống ở hai chỗ. Đài thiên văn có mái vòm tròn, mở ra được cho kính thiên văn. Quanh đài lại có một bức tường răng lược, cứ nhô lên, đi ngang, thụt xuống, lại đi ngang, vì lý do gì thì chẳng ai còn nhớ.

![Hình 1. Đài thiên văn với mái vòm và bức tường răng lược, cùng tờ mẫu điện tín.](figs/01-vi.svg)

Cậu Oliver cầm thước trèo lên, cứ mỗi xen-ti-mét lại ghi một chiều cao của mái. Cậu viết kín ba tờ điện tín rồi giáo sư Abel mới hỏi ai sẽ trả tiền. Cần ít nhất bao nhiêu con số để bác thợ dựng được một thứ mà ai nhìn cũng nhận ra?

## Mái nhà ghép từ các khối

Cô bé Alice chỉ đo mái ở năm điểm. Đơn vị là nửa bề rộng của mái, còn $x$ cho biết điểm đo cách chính giữa bao xa. (Ở đây $x$ đã biết. Các ẩn sẽ mang chữ $c$.)

| Điểm đo $x$ | −1 | −0,5 | 0 | 0,5 | 1 |
|---|---:|---:|---:|---:|---:|
| Chiều cao | 0 | 0,866 | 1 | 0,866 | 0 |

Mái là nửa đường tròn nên các chiều cao là $\sqrt{1-x^2}$. Nhưng không có công thức cũng chẳng sao. Năm chiều cao đọc trên thước là một bộ năm số, mà bộ năm số thì ta đã quen coi như một mũi tên.

Bác thợ chỉ cưa những hình đơn giản. Hãy đưa bác ba hình: tấm ván phẳng $1$, con dốc $x$ và cái bát $x^2$. Đo ở đúng năm điểm ấy thì mỗi hình cũng thành một cột. **Xấp xỉ** mái vòm nghĩa là pha ba hình lại, $c_0+c_1x+c_2x^2$, sao cho tổng bình phương các độ lệch nhỏ nhất:

$$\begin{bmatrix}1&-1&1\\1&-0{,}5&0{,}25\\1&0&0\\1&0{,}5&0{,}25\\1&1&1\end{bmatrix}\begin{bmatrix}c_0\\c_1\\c_2\end{bmatrix}\approx\begin{bmatrix}0\\0{,}866\\1\\0{,}866\\0\end{bmatrix}$$

Đến đây thì lại là bài toán cây táo. Đường cong đã thành một cột, các hình cũng thành cột, còn các lượng cần tìm, sách toán gọi là **hệ số**, thì đã có phương trình chuẩn lo.

Mái vòm bên trái giống bên phải, còn con dốc thì không. Tích vô hướng của con dốc với mái bằng $0$, với tấm ván và cái bát cũng bằng $0$, nên $c_1=0$. Còn lại hai phương trình chuẩn:

$$\begin{aligned}5c_0+2{,}5c_2&=2{,}732\\2{,}5c_0+2{,}125c_2&=0{,}433\end{aligned}$$

Phương trình sau trừ nửa phương trình đầu được $0{,}875c_2=-0{,}933$. Vậy $c_2=-1{,}07$, rồi $c_0=1{,}08$. Bức điện ghi "1,08; 0; −1,07" và mất ba xu. Người nhận điện tính tiền cả số $0$. Ông bảo: không có gì thì cũng vẫn là một con số.

![Hình 2. Ba hình và lượng của mỗi hình. Dấu trừ lật úp cái bát lại.](figs/02-vi.svg)

| Điểm đo | −1 | −0,5 | 0 | 0,5 | 1 |
|---|---:|---:|---:|---:|---:|
| Mái vòm | 0 | 0,866 | 1 | 0,866 | 0 |
| $1{,}08-1{,}07x^2$ | 0,013 | 0,813 | 1,080 | 0,813 | 0,013 |
| Lệch | −0,013 | 0,053 | −0,080 | 0,053 | −0,013 |

## Gần, nhưng gần ở đâu?

Đó mới là năm điểm. Chưa ai hỏi giữa các điểm ấy thì mái mới ra sao, mà ở đó hai vai mái bị xệ. Nếu cần giống cả mái thì phải đo ở nhiều điểm hơn, rồi nhiều hơn nữa, và mỗi bình phương phải nhân với bề rộng lát mái của điểm ấy. Khi các lát mỏng bao nhiêu cũng được, tổng kiểu ấy gọi là tích phân, viết bằng một chữ S kéo dài:

$$\int_{-1}^{1}\bigl(\text{mái}-\text{hỗn hợp}\bigr)^2\,dx$$

Các phương trình chuẩn vẫn như trước, chỉ thay tổng bằng tích phân. Nhưng nghiệm thì khác: $1{,}03-0{,}74x^2$.

| | Tổng bình phương ở năm điểm | Tổng bình phương tính trên cả mái |
|---|---:|---:|
| $1{,}08-1{,}07x^2$ | **0,012** | 0,030 |
| $1{,}03-0{,}74x^2$ | 0,175 | **0,003** |

Thi kiểu nào thì mái làm cho kiểu ấy thắng. Với năm điểm đo, hai chân mái chiếm hai lá phiếu trên năm. Với cả mái, chúng chỉ là hai điểm chẳng có bề rộng nào, nên mái thứ hai cứ việc kết thúc ở độ cao $0{,}29$, hở hẳn khỏi chỗ tựa. Muốn giống ở chỗ nào thì phải nói trước. Bác Henry không muốn dưới mép mái có khe hở, nên bác giữ mái thứ nhất.

![Hình 3. Mái vòm và hai cách xấp xỉ. Một cách tốt nhất ở năm chấm, cách kia tốt nhất trên cả bề rộng.](figs/03-vi.svg)

## Người nhận điện phát tài

Thật ra trước đó đã có một bức điện. Bác Henry tính tiết kiệm, nên lần đầu chỉ gửi một con số. Tấm ván phẳng tốt nhất cao đúng bằng chiều cao trung bình, $0{,}55$, và bác thợ gửi lại bản vẽ một cái hộp đựng mũ. Lần sau mới có cái bát. Giờ Oliver muốn thêm cả $x^4$, vì có nó thì ở cả năm điểm đo đều hết lệch. Nhưng hãy nhìn các con số:

| Các hình | Các lượng (bỏ bớt các số $0$) | Số cũ nào dùng lại được? |
|---|---|---|
| $1$ | $0{,}55$ | chưa có số cũ |
| $1$ và $x^2$ | $1{,}08$ và $-1{,}07$ | không số nào |
| $1$, $x^2$ và $x^4$ | $1{,}00$; $-0{,}38$ và $-0{,}62$ | không số nào |

Cứ thêm một hình là mọi lượng cũ đều sai. Bác thợ phải bỏ hết những gì đã cưa, còn người nhận điện lại bán từng con số thêm lần nữa. Nguyên nhân là các hình không vuông góc với nhau. Tấm ván và cái bát có một phần giống nhau, là phần phẳng, nên cái bát vào thì tấm ván phải nhường bớt.

Giá mà các cột vuông góc với nhau thì lượng nào tìm riêng lượng ấy. Khi đó thêm một cột mới, cũng vuông góc với chúng, thì các số cũ vẫn yên, như ta đã thấy ở truyện chiếc máy.

## Những con sóng dọc bức tường

Đến bức tường, giáo sư Abel chọn những hình khác, và ông lấy chúng từ nhà tắm của Oliver: một nốt nhạc ngân lên là một con sóng của không khí. Tường răng lược cứ lặp đi lặp lại, nên chỉ cần xét một đoạn, từ chân răng này tới chân răng kế. Gọi đoạn ấy là một vòng, $t$ đi từ $0$ đến $2\pi$, vì vành của một bánh xe bán kính $1$ dài đúng $2\pi$. Nửa đầu tường nhô lên, bằng $1$, nửa sau thụt xuống, bằng $-1$. Các hình lần này lấy từ một chiếc đu quay dựng đứng, bán kính cũng bằng $1$. Một đứa trẻ ngồi trên vành, bắt đầu từ bên phải và quay ngược chiều kim đồng hồ. Quay được góc $t$ thì **sin** của $t$, viết là $\sin t$, cho biết đứa trẻ cao hơn tâm bao nhiêu, còn côsin, $\cos t$, cho biết em ở bên phải tâm bao xa. Với $\sin 3t$ và $\sin 5t$, đu quay chạy nhanh gấp ba và gấp năm. Vậy trong đoạn ấy ba con sóng lên xuống lần lượt một, ba và năm lượt.

Mọi người đo ở mười hai điểm cách đều nhau. Điểm đầu tiên cách chỗ bắt đầu nửa bước, để không điểm nào rơi đúng vào chỗ tường nhảy bậc. Đây là sáu điểm đầu. Ở sáu điểm sau, cả hai sóng cùng đổi dấu, nên các tích lặp lại y như cũ.

| Điểm đo | 1 | 2 | 3 | 4 | 5 | 6 | Tổng |
|---|---:|---:|---:|---:|---:|---:|---:|
| $\sin t$ | 0,26 | 0,71 | 0,97 | 0,97 | 0,71 | 0,26 | |
| $\sin 3t$ | 0,71 | 0,71 | −0,71 | −0,71 | 0,71 | 0,71 | |
| Tích | 0,18 | 0,50 | −0,68 | −0,68 | 0,50 | 0,18 | **0** |

Tích vô hướng bằng $0$, và chọn hai sóng nào trong ba sóng này cũng vậy. Có lý do cả. Công thức biến tích thành tổng, mà ở đây ta mượn chứ không chứng minh, cho biết $\sin t\cdot\sin3t$ bằng nửa hiệu của hai sóng khác, $\cos2t$ và $\cos4t$. Vậy chỉ cần biết mỗi sóng ấy có tổng bằng $0$.

Cứ nghĩ tới mười hai đứa trẻ ở cách đều quanh vành đu quay và cùng kéo ra ngoài, đứa nào cũng mạnh như nhau. Đu quay đứng yên, vì chẳng có hướng nào hơn hướng nào. Lực kéo của mỗi đứa gồm hai phần: phần kéo lên lớn bằng độ cao của đứa trẻ so với tâm, phần kéo sang phải lớn bằng khoảng cách sang phải. Vậy các độ cao, đứa ở dưới mang dấu trừ, cộng lại bằng $0$, và các khoảng cách sang phải cũng thế. Mười hai số của một con sóng chính là những độ cao hay những khoảng cách như vậy. Sóng nhanh hơn thì ghé các chỗ trên vành theo thứ tự khác, hoặc chỉ ghé vài chỗ nhưng mỗi chỗ nhiều lần: $\cos4t$ ghé ba chỗ, mỗi chỗ bốn lần. Tổng chỉ khác $0$ khi sóng lên xuống đúng mười hai lượt, hay một bội của mười hai, vì khi ấy cứ mỗi bước sóng lại về đúng chỗ cũ.

![Hình 4. Mười hai lực kéo bằng nhau quanh một vòng tròn triệt tiêu nhau. Vì thế các độ cao cộng lại bằng 0, các khoảng cách sang phải cũng vậy.](figs/04-vi.svg)

Vậy các sóng đôi một vuông góc, và lượng của sóng nào tìm riêng sóng ấy. Trước hết lấy tích vô hướng của bức tường với con sóng. Rồi chia cho tích vô hướng của con sóng với chính nó. Tích sau bằng $6$, vì các bình phương ở hàng đầu là $0{,}07$, $0{,}50$ và $0{,}93$, mỗi số gặp bốn lần. Với sóng thứ nhất, ta được $7{,}73/6=1{,}29$. Lượng như thế gọi là **hệ số Fourier**. Những sóng lên xuống hai hay bốn lượt, và cả các sóng côsin, đều có lượng bằng $0$ trên bức tường này.

| Điện tín | Số mới | Tổng bình phương còn lại | Các số cũ |
|---|---:|---:|---|
| chưa gửi gì | | 12 | |
| $\sin t$ | 1,29 | 2,05 | |
| $\sin3t$ | 0,47 | 0,71 | giữ nguyên |
| $\sin5t$ | 0,35 | 0 | giữ nguyên |

Số $12$ lại là một dải ruy băng, dài bằng bình phương độ dài của bức tường. Mỗi sóng cắt khúc riêng của mình và để yên các khúc khác: $12-6\cdot1{,}29^2$ vào khoảng $2$. Bác thợ có thể bắt tay vào cưa ngay sau đồng xu đầu tiên.

![Hình 5. Một, hai rồi ba con sóng. Mười hai chấm là các điểm đo.](figs/05-vi.svg)

::: {.verse}
**Dựng nhà qua dây thép**

| Tin đầu: mái bằng phẳng.
| Bác thợ cưa xong ngay.
| Tin sau: xin bỏ hết,
| Có ba số mới đây.
|
| Tin ba: bỏ cả nhé,
| Lại số khác thay vào.
| Bác quét đống mùn gỗ,
| Thở dài: biết làm sao!
|
| Rồi sóng về từng số,
| Số mới đứng cạnh thôi.
| Bao nhiêu tấm đã xẻ
| Cứ để yên, bác ơi.
:::

## Cặp sừng và bánh xe

Ở mười hai điểm đo, độ lệch bằng $0$, nhưng giữa các điểm ấy bức tường vẫn dập dềnh như mặt biển. Vậy lấy thêm điểm đo và thêm sóng. (Lượng đầu tiên khi ấy đổi chút ít, từ $1{,}29$ thành $4/\pi=1{,}27$, vì bây giờ tính cho cả bức tường.) Khi đó tổng bình phương trên cả bức tường, tính bằng tích phân, nhỏ tới mức nào cũng được. Chỉ có một thứ mãi không hết. Cạnh mỗi chỗ tường nhảy bậc, tổng các sóng vọt quá đỉnh, và dù thêm bao nhiêu sóng, chỗ cao nhất vẫn quanh quẩn ở $1{,}18$, trong khi tường chỉ cao $1$. Con số này ta lấy từ sách ra. Không con sóng nào có bậc nhảy cả. Một tổng các sóng muốn leo vách đứng thì phải lấy đà thật nhanh, và không dừng ngay lại được. Cặp sừng cứ hẹp dần mà vẫn cao nguyên. Bình phương tối thiểu chẳng để ý, vì phép ấy tính diện tích, mà cái sừng mảnh thì gần như chẳng có diện tích gì. Bác thợ bèn lấy giấy nhám.

![Hình 6. Ba con sóng và hai mươi lăm con sóng. Cặp sừng hẹp lại nhưng vẫn cao.](figs/06-vi.svg)

Rắc rối thứ hai là của Oliver. Để đỡ mất công, cậu chỉ nhìn sóng $\sin3t$ bốn lần trong một vòng, và ghi được $0;-1;0;1$. Đó cũng chính là các số của $-\sin t$, một con sóng chậm chạy theo chiều ngược lại. Chỉ nhìn bốn lần thì không ai phân biệt nổi hai sóng ấy. Bánh xe trong phim cũng vậy: giữa hai tấm hình bánh quay được ba phần tư vòng, mắt lại tưởng bánh lùi một phần tư vòng, nên ta thấy xe chạy tới mà bánh quay lui. Hiện tượng này gọi là **chồng phổ**: sóng nhanh đội lốt sóng chậm. Muốn tránh thì trong mỗi lượt lên xuống của con sóng nhanh nhất phải nhìn hơn hai lần. Vì thế mười hai điểm đo dùng được cho các sóng tới năm lượt, chứ không tới sáu.

![Hình 7. Nhìn bốn lần trong một vòng. Sóng nhanh và sóng chậm đi qua cùng những chấm ấy.](figs/07-vi.svg)

Muốn thu nhỏ một bài hát để cất vào điện thoại, người ta cũng làm gần giống như vậy. Âm thanh được đo khoảng bốn mươi bốn nghìn lần mỗi giây, tức là hơn hai lần trong mỗi lượt lên xuống của con sóng nhanh nhất mà tai nghe được. Rồi người ta tính lượng của từng sóng, giữ những lượng lớn và bỏ những lượng nhỏ. Chừng nào các sóng còn vuông góc với nhau, dải ruy băng cho biết tổng bình phương đã bỏ đi là bao nhiêu.

## Con đường đã đi

![Hình 8. Từ một đường cong đến vài con số.](figs/08-vi.svg)

::: {.verse}
**Ghép sóng thành tường**

| Đường cong đo đạc từng nơi,
| Chọn vài ba mảnh mà chơi ghép hình.
| Mảnh nào vuông góc phân minh,
| Lượng riêng tự tính một mình cũng ra.
| Chỗ tường nhảy, sóng vượt qua,
| Cái sừng dẫu hẹp vẫn là sừng cao.
| Nhìn thưa thì biết thế nào,
| Sóng nhanh đội lốt lọt vào, ai hay!
:::

Mô hình tới đúng sáng hôm tiệc. Mái không có khe hở nào mắt nhìn ra được, cặp sừng đã được chà nhẵn, và Euclid là kẻ đầu tiên ngồi lên nóc. Cùng chuyến thư ấy có một lá thư cho bác Henry, của một người bạn ở bên kia núi. Bác cầm lá thư ở một góc, như người ta cầm con cua. Trong thư chỉ có một lỗi nho nhỏ thôi, bác bảo, và chính nó làm bác sợ. Nhưng lỗi nhỏ thì vẫn cứ nhỏ, chẳng phải thế sao?

## Bí mật toán học

> **Xấp xỉ tại các điểm đo.** Đo một đường cong $f$ và các hình $\varphi_1,\dots,\varphi_n$ ở cùng những điểm như nhau. Các hình đo được là các cột của $A$, đường cong đo được là $\mathbf f$. Nếu các cột độc lập tuyến tính thì có đúng một bộ lượng tốt nhất, là nghiệm của $A^{\mathsf T}A\hat{\mathbf c}=A^{\mathsf T}\mathbf f$. Với cả đường cong trên đoạn $[a;b]$, thay mỗi tích vô hướng bằng $\int_a^bf(x)g(x)\,dx$.
>
> **Các hình vuông góc.** Nếu các cột $\mathbf a_1,\dots,\mathbf a_n$ khác vector $\mathbf 0$ và đôi một vuông góc thì
> $$\hat c_j=\frac{\mathbf a_j\cdot\mathbf f}{\mathbf a_j\cdot\mathbf a_j},$$
> và không lượng nào thay đổi khi thêm một cột mới vuông góc với tất cả các cột ấy.
>
> **Các sóng.** Cho $N\ge3$ điểm đo chia đều một vòng. Khi đó $1$, $\cos jt$ và $\sin jt$, với mọi số nguyên $j$ thỏa mãn $1\le j<N/2$, cho những cột đôi một vuông góc. Tích vô hướng của mỗi cột với chính nó là $N$ đối với $1$ và $N/2$ đối với mỗi sóng.

Chữ $\varphi$ là chữ f của người Hy Lạp, ở đây chỉ một hình. $[a;b]$ gồm mọi điểm từ $a$ đến $b$. Dòng cuối cho biết cách tìm lượng của một sóng: nhân đường cong với sóng ở từng điểm, cộng lại, rồi chia cho $N/2$. Lượng của $1$ là trung bình của $\mathbf f$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường cong là một cột | Năm chiều cao đọc trên thước | Dùng bình phương tối thiểu cho hình dạng |
| Các hình để ghép | Tấm ván, con dốc, cái bát trên bàn thợ | Nói được nhiều bằng ít con số |
| Gần, nhưng ở đâu? | Hai chân mái chiếm hai phiếu trên năm | Quyết định cần khớp chỗ nào trước khi tính |
| Các hình trùng nhau một phần | Người nhận điện bán lại từng con số | Biết vì sao các lượng cũ thay đổi |
| Sóng vuông góc | Đám trẻ kéo chiếc đu quay | Tìm mỗi lượng bằng một tích vô hướng |
| Cặp sừng ở bậc nhảy | Con sóng leo vách không dừng ngay được | Đừng chờ một góc vuông hoàn hảo |
| Chồng phổ | Bánh xe trong phim quay lui | Nhìn hơn hai lần trong mỗi lượt lên xuống |

## Thử nghĩ xem

1. Một đường cong được đo ở bốn điểm chia đều một vòng, $t=0$, một phần tư, một nửa và ba phần tư vòng, được các chiều cao $1;2;3;2$. Hãy tìm lượng của $1$, $\cos t$ và $\sin t$.
2. Bác thợ đánh mất phần cuối của một bức điện. Trong hai mẩu còn lại, mẩu nào vẫn dùng được: "1,29" của bức tường, hay "1,08" của mái vòm?
3. Một cuốn phim chiếu $24$ hình mỗi giây. Một bánh xe có một nan hoa sơn trắng quay $23$ vòng mỗi giây. Ta nhìn thấy gì?

::: {.answers}
**Lời giải.** 1. Trung bình là $2$. Ở bốn điểm ấy $\cos t$ là $1;0;-1;0$, nên lượng của nó là $(1-3)/2=-1$. Còn $\sin t$ là $0;1;0;-1$, nên lượng của nó là $(2-2)/2=0$. Đường cong $2-\cos t$ đi qua đủ bốn điểm. 2. Mẩu "1,29". Đó là lượng tốt nhất của sóng thứ nhất, dù phía sau có thêm sóng nào hay không. Còn tấm ván cao $1{,}08$ thì cao hơn cả mái; nếu chỉ có một tấm ván, chiều cao tốt nhất là $0{,}55$. 3. Cứ sang một hình, chiếc nan hoa lại thiếu $1/24$ vòng mới tới chỗ cũ. Bánh xe trông như đang quay lui, mỗi giây một vòng.
:::

## Ghi chú lịch sử

**Một hội đồng không hài lòng.** Joseph Fourier viết về sự truyền nhiệt, và trong công trình ấy ông ghép các hàm số từ sin và côsin. Bản khảo luận của ông được đọc trước Viện Paris ngày 21 tháng 12 năm 1807. Hội đồng xem xét gồm Lagrange, Laplace, Monge và Lacroix. Năm 1808, Lagrange và Laplace phản đối đúng những tổng sóng ấy, và Fourier giải thích thêm cũng không thuyết phục được họ. Khi Viện lấy sự truyền nhiệt làm đề tài giải thưởng năm 1811, Fourier gửi bản khảo luận cũ cùng phần viết thêm và đoạt giải, dù bản nhận xét vẫn còn chê. Ngày nay những tổng như thế gọi là chuỗi Fourier, và mỗi lượng trong đó là một tích vô hướng.

*Nguồn: MacTutor History of Mathematics, "Jean Baptiste Joseph Fourier".*
