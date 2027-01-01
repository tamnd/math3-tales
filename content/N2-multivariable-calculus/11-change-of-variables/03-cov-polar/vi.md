---
title: Ai cũng được năm xentimét bánh
form: 2
quote: "Ai tìm thấy cái thước dây trong lớp kem thì cứ giữ lấy mà dùng."
by: "Mẩu giấy dán trên tủ bếp trong căn nhà gỗ"
---

Buổi chiều có bánh ngọt. Cái bánh hình tròn, chính giữa có một quả dâu đỏ. Người đo băng lại có bốn cái khuôn tròn lồng vừa vào nhau, nên bánh được cắt thành vòng. Oliver nhận việc cắt. Cậu căng thước dây qua lớp kem bốn lần rồi tuyên bố: vòng nào cũng rộng đúng $5$ xentimét. Không ai hơn ai lấy một milimét.

Phần chính giữa có quả dâu, cậu giữ cho mình. Hai miếng là hết. Vòng kế tiếp về tay người đo băng, vòng sau nữa là của Alice. Vòng ngoài cùng thuộc về giáo sư Abel. Ông đã khẽ xin đúng vòng ấy, và bây giờ ông ngồi sau nó như ngồi sau một bức tường vườn. Mèo Euclid chờ dưới gầm bàn.

Ai cũng nhận cùng một con số, vậy mà Oliver vẫn đói. Thật ra mỗi người được bao nhiêu bánh?

## Gấp bảy lần

Từ giữa bánh ra rìa là $20$ xentimét. Hình tròn bán kính $r$ có diện tích $\pi r^2$. Vậy lấy hình tròn lớn, khoét bỏ hình tròn nhỏ bên trong, phần còn lại là cái vòng. Sách toán gọi nó là **hình vành khăn**.

![Hình 1. Cái bánh nhìn từ trên xuống, với bốn nhát cắt ở 5, 10, 15 và 20 xentimét.](figs/01-vi.svg)

| Vòng của | Từ | Đến | Diện tích, cm² | Phần của cái bánh |
|---|---:|---:|---:|---:|
| Oliver | 0 | 5 | $25\pi\approx79$ | 1/16 |
| Người đo băng | 5 | 10 | $75\pi\approx236$ | 3/16 |
| Alice | 10 | 15 | $125\pi\approx393$ | 5/16 |
| Abel | 15 | 20 | $175\pi\approx550$ | 7/16 |

Giáo sư được gấp bảy lần Oliver. Các vòng rộng như nhau nhưng dài ngắn khác nhau. Một vòng dày mà cắt ra duỗi thẳng thì rách mất. Vậy trước hết hãy cắt nó thành thật nhiều vòng mảnh như sợi chỉ. Một sợi chỉ duỗi thẳng ra thì hầu như không thay đổi. Xếp các sợi nọ dưới sợi kia, sợi ngắn nhất ở trên cùng. Chúng lấp đầy một dải có hai đầu xiên: mép trên dài bằng đường tròn phía trong, mép dưới dài bằng đường tròn phía ngoài. Dải ấy to bằng một hình chữ nhật có chiều dài trung bình, tức là bằng đường tròn chạy giữa lòng cái vòng.

![Hình 2. Các sợi của bốn vòng bánh được duỗi thẳng và xếp sợi nọ dưới sợi kia. Mỗi dải cao 5 xentimét. Cả bốn ghép thành một tam giác.](figs/02-vi.svg)

Bốn dải ghép lại vừa khít một tam giác. Tam giác ấy cao bằng bán kính $R$, đáy là đường tròn dài nhất, $2\pi R$, và một nửa chiều cao nhân đáy là $\pi R^2$, đúng công thức quen thuộc của hình tròn.

::: {.verse}
**Bốn vòng bánh ngọt**

| Bánh tròn thước nhỏ cầm tay,
| Vòng nào cũng rộng thế này là năm.
| Miếng trong có quả dâu nằm,
| Cậu giành lấy trước, chăm chăm múc liền.
| Giáo sư nhận miếng ngoài viền,
| Ăn đi ăn lại còn nguyên nửa vòng.
|
| Con mèo liếm mép vừa xong,
| Năm xentimét cũng mong được phần.
| Cậu ngồi ngẫm lại bao lần:
| Bề ngang vẫn thế, vòng gần ngắn hơn.
:::

## Một mẩu giữa hai vòng và hai tia

Tấm lưới hôm qua còn có các tia nữa. Một chỗ trên băng được gọi tên bằng khoảng cách $r$ tới điểm giữa và góc quay $t$. Hai con số ấy gọi chung là **tọa độ cực**. Ở Chương 4 chúng đã xuất hiện trên một tấm cao su, còn ở đây chúng mới thật đúng chỗ. Mỗi ô của lưới này nằm giữa hai vòng và hai tia. Hôm qua, diện tích của nó "gần bằng" $r$ nhân bước ra ngoài nhân góc quay. Lần này người đo băng không chịu chữ "gần", vì bác cũng bán băng theo từng mẩu như thế.

Một miếng hình quạt có góc quay $t$ là một phần của hình tròn: trong cả vòng $2\pi$ nó chiếm $t$. Vậy hình quạt bán kính $b$ có diện tích $\frac t{2\pi}\cdot\pi b^2=\frac12b^2t$. Bỏ đi hình quạt nhỏ bán kính $a$, ta còn

$$\tfrac12b^2t-\tfrac12a^2t=\frac{a+b}2\cdot(b-a)\cdot t$$

![Hình 3. Hình quạt lớn bỏ đi hình quạt nhỏ. Diện tích còn lại là bán kính trung bình nhân bề rộng nhân góc quay, không phải làm tròn chút nào.](figs/03-vi.svg)

Đó là bán kính trung bình nhân bề rộng nhân góc quay. Mẩu dày hay mẩu mỏng, công thức đều đúng hẳn. Khi mẩu băng co lại về một chỗ, bán kính trung bình trở thành $r$ của chỗ ấy, và trong tích phân người ta viết

$$dA=r\,dr\,dt$$

Ký hiệu $dA$ chỉ một mẩu diện tích nhỏ, $dr$ là bước ra ngoài, $dt$ là góc quay. Vậy hệ số của tấm lưới này là $r$, đúng con số mà định thức đã cho hôm qua.

Bây giờ có thể đo sông băng tới tận mép. Dùng hộp vuông thì phải chọn: hoặc có góc chìa ra ngoài, hoặc có kẽ hở bỏ lại. Còn vòng tròn thì dừng đúng ở chỗ băng dừng.

![Hình 4. Cùng một mặt sàn tròn, một bên dùng hộp vuông, một bên dùng vòng và tia. Ở bên trái, hộp màu cam nào cũng chìa ra ngoài.](figs/04-vi.svg)

Trên giấy, nếu lấy $r$ và $t$ làm hai trục, hình tròn biến thành hình chữ nhật: $r$ từ $0$ đến $R$, $t$ từ $0$ đến $2\pi$. Ai quên hệ số sẽ lấy luôn hình chữ nhật này làm hình tròn và được $2\pi R$. Có một phép thử nhanh để phát hiện. Cái bánh to gấp đôi về mọi hướng thì có diện tích gấp bốn, cũng như bốn viên gạch vuông ghép thành một ô vuông cạnh gấp đôi. Nhưng $2\pi R$ chỉ tăng gấp đôi, nên nó không thể là một diện tích.

![Hình 5. Tờ giấy và hình tròn, với bán kính 1/2 rồi bán kính 1. Tờ giấy to gấp đôi, còn hình tròn to gấp bốn.](figs/05-vi.svg)

## Đống tuyết sau nhà

Ăn bánh xong phải có người đi dọn tuyết, mà trong nhà có một người ăn rất ít. Đống tuyết sau nhà hình tròn, từ giữa ra rìa $2$ mét, cao $4$ mét. Tại chỗ $(x;\ y)$ nó cao $4-x^2-y^2$ mét. Xe trượt mỗi chuyến chở được một mét khối. Oliver phải đi bao nhiêu chuyến?

Nếu cắt thành từng lát từ tây sang đông thì tổng này khó, vì hai đầu lát nào cũng dính một căn bậc hai, $x=\pm\sqrt{4-y^2}$. Nhưng theo định lý Pythagoras, $x^2+y^2$ là bình phương khoảng cách tới điểm giữa. Vậy chiều cao là $4-r^2$, và đi dọc theo một vòng thì nó không đổi. Trước hết Alice lấy bốn vòng, mỗi vòng rộng nửa mét, và đo chiều cao ở giữa lòng mỗi vòng.

![Hình 6. Đống tuyết, và mặt sàn của nó nhìn từ trên xuống với bốn vòng. Ở giữa, đống tuyết được thay bằng bốn vòng, mỗi vòng một chiều cao.](figs/06-vi.svg)

| Vòng, tính bằng mét | Chiều cao ở giữa vòng | Diện tích vòng | Lượng tuyết |
|---|---:|---:|---:|
| 0 đến 0,5 | 3,94 | 0,79 | 3,09 |
| 0,5 đến 1 | 3,44 | 2,36 | 8,10 |
| 1 đến 1,5 | 2,44 | 3,93 | 9,57 |
| 1,5 đến 2 | 0,94 | 5,50 | 5,15 |

Bốn vòng cho khoảng $25{,}92$ mét khối, còn hai mươi vòng mỏng hơn cho $25{,}16$. Nhiều tuyết nhất là vòng thứ ba, nơi cả chiều cao lẫn chiều dài của vòng đều kha khá. Tích phân thì cho đúng con số cần tìm. Góc quay không ảnh hưởng gì tới chiều cao, nên nó góp vào thừa số $2\pi$, và còn lại

$$2\pi\int_0^2(4-r^2)\,r\,dr=2\pi\,(8-4)=8\pi\approx25{,}13$$

Lưỡi dao của Chương 10 cũng cho kết quả ấy. Ở độ cao $h$, lát cắt của đống tuyết là một hình tròn có $r^2=4-h$, diện tích $\pi(4-h)$, và cộng mọi lát từ $0$ đến $4$ ta được $16\pi-8\pi=8\pi$. Hai mươi sáu chuyến, Alice báo. Oliver hỏi có bỏ bớt được lát nào không.

## Quả táo, và cây cột giữa tuyết

Vòng và tia không chỉ dùng cho hình tròn. Trong bếp, Alice bổ đôi một quả táo, dọc từ cuống xuống. Cô đo từ cái hõm nhỏ chỗ cuống táo, và tính góc quay $t$ từ hướng thẳng xuống dưới. Thẳng xuống dưới, vỏ táo cách hõm $6$ xentimét, sang mỗi bên $3$ xentimét, ngược lên trên là $0$, tức là ngay tại hõm. Gọi $3$ xentimét là một nấc. Ba khoảng cách ấy là $2$, $1$ và $0$ nấc, và với quả táo này, theo góc $t$ vỏ táo cách hõm $1+\cos t$ nấc.

![Hình 7. Nửa quả táo. Tầm với của tia tùy vào hướng của nó. Một hình quạt được tô màu.](figs/07-vi.svg)

Trên giấy, đây là miền nằm dưới một đường cong: với mỗi góc quay, $r$ đi từ $0$ đến $1+\cos t$. Trước hết cộng dọc theo tia, được một nửa bình phương tầm với, y như ở hình quạt. Rồi cộng theo góc quay:

$$\begin{gathered}\tfrac12\int_0^{2\pi}(1+2\cos t+\cos^2t)\,dt\\=\tfrac12(2\pi+0+\pi)=\tfrac{3\pi}2\end{gathered}$$

Có số $0$ vì trong trọn một vòng, cosin vượt lên trên $0$ bao nhiêu thì cũng tụt xuống dưới $0$ bấy nhiêu. Số $\pi$ cuối cùng là một nửa của $2\pi$: đi trọn một vòng, $\cos^2t$ và $\sin^2t$ có tổng như nhau, mà cộng lại thì chúng luôn bằng $1$. Vậy mặt cắt quả táo có diện tích bằng khoảng $4{,}71$ ô vuông cạnh $3$ xentimét. Có một điều phải để ý. Ở đây tia nào cũng ra khỏi quả táo một lần rồi không quay lại. Nếu một tia ra rồi lại vào, phải cộng từng đoạn của nó.

Chuyện còn lại là một cây cột đứng giữa đụn tuyết. Càng gần cột tuyết càng dày, và giáo sư Abel hỏi: nếu nó dày lên mãi không giới hạn thì sao? Cứ cho rằng ở khoảng cách $r$, tuyết dày $\frac1r$ mét, hoặc dày tới $\frac1{r^2}$ mét, và đụn tuyết trải ra tới $1$ mét. Khi ấy lượng tuyết có vô hạn không?

Hãy chia thành những vòng mỗi lần nhỏ đi một nửa: từ $1$ đến $\frac12$, từ $\frac12$ đến $\frac14$, cứ thế. Vòng sau là vòng trước thu nhỏ một nửa, nên mặt sàn chỉ bằng một phần tư. Nếu tuyết dày $\frac1r$ thì ở vòng sau nó dày gấp đôi. Một phần tư nhân hai là một nửa, vậy lượng tuyết cứ giảm đi một nửa. Nếu tuyết dày $\frac1{r^2}$ thì nó dày gấp bốn, mà một phần tư nhân bốn là một.

| Vòng | từ 1 đến 1/2 | từ 1/2 đến 1/4 | từ 1/4 đến 1/8 | từ 1/8 đến 1/16 | Mọi vòng |
|---|---:|---:|---:|---:|---:|
| Dày 1/r | 3,14 | 1,57 | 0,79 | 0,39 | 6,28 |
| Dày 1/r² | 4,36 | 4,36 | 4,36 | 4,36 | vô hạn |

![Hình 8. Hai đụn tuyết nhìn từ bên cạnh, và bên dưới là lượng tuyết của từng vòng. Bên trái, các thanh cứ ngắn đi một nửa. Bên phải, chúng dài bằng nhau. Hai đường cong còn lên mãi, hình vẽ chỉ dừng ở 8 mét.](figs/08-vi.svg)

Đụn thứ nhất không có điểm cao nhất, vậy mà chỉ chứa $2\pi$ mét khối tuyết, vì $3{,}14$ cộng một nửa của nó, cộng một phần tư của nó, cứ thế mãi, thì được hai lần $3{,}14$. Đụn thứ hai thì chở mãi không hết. Khác nhau là nhờ hệ số $r$, vì ở gần cột nó nhỏ.

Ở một nơi rất xa cái bánh này, ra đa thời tiết cũng làm việc với tấm lưới ấy. Nó quay tròn, phát một đợt sóng ngắn theo từng hướng, rồi biết được ở mỗi khoảng cách mưa nhiều hay ít. Các ô của nó là những mẩu nằm giữa hai vòng và hai tia. Ai muốn cộng lượng mưa trên cả vùng thì phải nhân mỗi ô với khoảng cách của nó, nếu không mưa ở xa sẽ bị tính thiếu.

## Con đường đã đi

![Hình 9. Từ những vòng bánh to nhỏ khác nhau tới hệ số r, và những thứ đã đo được nhờ nó.](figs/09-vi.svg)

Buổi tối, Alice và Oliver lại cắt một cái bánh mới bằng mấy cái khuôn. Lần này Oliver không căng thước lên lớp kem nữa. Cậu xin vòng ngoài cùng. Người đo băng lấy trên kệ xuống một quả cầu gỗ to bằng cái bánh và xoay nó trong tay. Cái bánh nhìn từ trên thì tròn, nhìn ngang thì dẹt. Còn quả cầu tròn về mọi hướng, tấm lưới nào mới hợp với nó?

## Bí mật toán học

> **Tích phân trong tọa độ cực.** Cho $\alpha<\beta\le\alpha+2\pi$, và cho hai hàm liên tục $g$, $h$ với $0\le g\le h$. Gọi $E$ là tập hợp mọi điểm $(r\cos\theta;\ r\sin\theta)$ có $\alpha\le\theta\le\beta$ và $g(\theta)\le r\le h(\theta)$. Khi đó với mọi hàm $f$ liên tục trên $E$
>
> $$\begin{gathered}\iint_Ef\,dA\\=\int_\alpha^\beta\!\int_{g(\theta)}^{h(\theta)}f(r\cos\theta;\ r\sin\theta)\,r\,dr\,d\theta\end{gathered}$$
>
> **Độ dày không giới hạn.** Với $p>0$, hàm $r^{-p}$ không có giá trị tại gốc tọa độ. Vậy trước hết lấy vành khăn $\varepsilon\le r\le R$, rồi cho $\varepsilon$ dần về $0$:
>
> $$2\pi\int_\varepsilon^R r^{-p}\,r\,dr$$
>
> Nếu $p<2$ thì có giới hạn hữu hạn, và ta nói **tích phân suy rộng** trên hình tròn bán kính $R$ **hội tụ**. Nếu $p\ge2$ thì nó tăng mãi, và tích phân suy rộng **phân kỳ**.

Cách đọc các ký hiệu: $\theta$, chữ Hy Lạp đọc là têta, là góc quay mà trong truyện gọi là $t$. Góc quay đi từ $\alpha$ đến $\beta$, đọc là anpha và bêta, nhiều nhất là một vòng. Theo hướng $\theta$, miền bắt đầu ở khoảng cách $g(\theta)$ và kết thúc ở $h(\theta)$. Chỗ ở khoảng cách $r$ theo hướng ấy là $(r\cos\theta;\ r\sin\theta)$. Ký hiệu $r^{-p}$ nghĩa là $\frac1{r^p}$, còn $\varepsilon$, đọc là épxilon, là bán kính của hình tròn nhỏ tạm bỏ ra. Từ một vòng sang vòng nhỏ bằng nửa nó, lượng tuyết được nhân với $2^{p-2}$, và số này nhỏ hơn $1$ đúng khi $p<2$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Những vòng rộng bằng nhau | Hai miếng của Oliver và bức tường của Abel | Thấy rằng khoảng cách cũng phải tính vào |
| Bán kính trung bình nhân bề rộng nhân góc quay | Hình quạt lớn bỏ hình quạt nhỏ | Tính đúng diện tích của một mẩu |
| Hệ số $r$ | Hình tròn thành hình chữ nhật trên giấy | Lấy tổng trên mọi thứ tròn |
| To gấp đôi, diện tích gấp bốn | Hai cái bánh | Phát hiện khi quên hệ số |
| Mỗi hướng một tầm với | Quả táo | Đo những miền không phải hình tròn |
| Những vòng nhỏ dần một nửa | Cây cột giữa đụn tuyết | Biết độ dày vô hạn có chứa một lượng hữu hạn không |

## Thử nghĩ xem

1. Hai người muốn chia đều cái bánh bằng một nhát cắt tròn. Nhát cắt phải cách điểm giữa bao nhiêu?
2. Lật đống tuyết thành một cái hõm: trong một cái bồn tròn bán kính $2$, cao $4$, tuyết ở chỗ $(x;\ y)$ dày $x^2+y^2$ mét. Có bao nhiêu tuyết? Hãy so với đống tuyết sau nhà.
3. Một đụn tuyết thứ ba dày $\frac1{r\sqrt r}$. Từ vòng này sang vòng nhỏ bằng nửa nó, lượng tuyết được nhân với số nào, và tổng cộng có hữu hạn không?

::: {.answers}
**Lời giải.** 1. Hình tròn bên trong phải chiếm nửa diện tích, nên $r^2=200$ và $r\approx14{,}1$ xentimét, xa hơn nhiều so với nửa đường ra rìa. 2. Tích phân là $2\pi\int_0^2r^2\cdot r\,dr=2\pi\cdot4=8\pi$, bằng đúng đống tuyết kia. Úp ngược đống tuyết xuống thì nó vừa khít cái hõm, và cả hai lấp đầy cái bồn $\pi\cdot4\cdot4=16\pi$ mét khối. 3. Khi khoảng cách giảm một nửa, độ dày tăng $2\sqrt2\approx2{,}83$ lần, còn mặt sàn chỉ bằng một phần tư. Vậy vòng sau có khoảng $0{,}71$ lượng tuyết của vòng trước. Số ấy nhỏ hơn $1$ nên tổng cộng là hữu hạn. Tính tích phân ta được $4\pi$.
:::

## Ghi chú lịch sử

**Hình tròn hóa tam giác.** Archimedes có một tác phẩm mang tên Phép đo hình tròn. Định lý đầu tiên trong đó nói rằng diện tích hình tròn bằng diện tích một tam giác vuông có hai cạnh góc vuông là bán kính và chu vi của hình tròn ấy. Vậy ai biết chu vi thì cũng biết diện tích. Để tìm chu vi, ông dùng những đa giác $96$ cạnh nằm trong và nằm ngoài hình tròn, và thấy rằng $\pi$ ở giữa $3\frac{10}{71}$ và $3\frac17$. Tam giác của ông có cùng chiều cao và cùng đáy với tam giác ghép từ bốn dải bánh.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Squaring the circle" và "Archimedes", MacTutor.*

**Ai đếm bằng góc quay trước?** Isaac Newton mô tả mười loại tọa độ trong một tác phẩm viết khoảng năm 1671, và tọa độ cực là một trong số đó. Nhưng mãi đến năm 1736 tác phẩm ấy mới được in. Trong lúc đó, năm 1691, Jakob Bernoulli đã công bố ý tưởng này trên tạp chí Acta eruditorum. Cái tên còn đến muộn hơn. Các tác giả Ý thế kỷ 18 đã dùng nó, còn trong tiếng Anh người ta gặp nó năm 1816, trong bản dịch một cuốn sách giáo khoa của Lacroix. Lần nào ý tưởng cũng như nhau: gọi tên một chỗ bằng một khoảng cách và một góc quay.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor.*
