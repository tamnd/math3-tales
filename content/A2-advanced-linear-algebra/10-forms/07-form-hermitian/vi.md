---
title: Có cộng, có trừ, không có i
form: 2
quote: "Tôi đã thay đổi hoàn toàn. Giờ tôi nhìn về hướng bắc."
by: "Con gà chỉ gió trên nóc nhà, trả lời báo chí"
---

Oliver đứng yên một chỗ, chỉ xoay người một phần tư vòng, thế là dấu cộng hóa thành dấu trừ. Mà bà thợ lát nền thì vừa ghi dấu cộng ấy vào sổ xong, lại ghi bằng mực.

Máy đo mới được chở tới sáng nay. Nó sẽ nằm dưới một cỗ máy có những mặt số không chỉ biết tiến với lùi mà còn biết quay. Vì vậy dưới mỗi đế đồng có hai cái đĩa nhỏ, trên mỗi đĩa gắn một cái que. Que có độ dài và có hướng, nên mỗi đĩa giữ được một số phức: $1$ chỉ sang phải, $i$ chỉ lên trên, $-1$ chỉ sang trái. Nhân với $i$ tức là quay một phần tư vòng. Tấm biển của máy là

$$A=\begin{pmatrix}2&i\\-i&2\end{pmatrix},$$

và Oliver đọc nó như đã đọc mọi tấm biển trong chương này: số bên trái nhân số trên biển nhân số bên phải, được bốn tích, cộng lại. Đặt $(1;\ 1)$ dưới cả hai chân, cậu được $2+i-i+2=4$. Dấu cộng! Bà thợ chấm bút vào mực. Rồi cậu quay sang khoe với Alice, và mọi cái que cùng quay theo. Bây giờ dưới cả hai chân là $(i;\ i)$, và kim chỉ $-4$.

Bà thợ gạch dấu cộng đi. Oliver xoay thêm một phần tư vòng, lại ra cộng. Chưa đủ một vòng mà trang giấy đã thủng một lỗ.

![Hình 1. Oliver xoay người, và theo quy tắc cũ thì số chỉ cũng quay, nhanh gấp đôi. Sau một phần tám vòng máy chỉ 4i, sau một phần tư vòng máy chỉ −4. Chỉ vẽ một đĩa thay cho cả bốn đĩa dưới hai đế, vì chúng chỉ cùng một hướng.](figs/01-vi.svg)

Ở giữa chừng còn rắc rối hơn. Xoay được một phần tám vòng thì máy chỉ $4i$, mà sổ của bà thì làm gì có cột nào cho số ấy.

Cái nền chẳng có lỗi gì. Với máy đo song tuyến tính, nếu cả hai chân cùng được nhân với $c$ thì thừa số ấy được đưa ra ngoài hai lần: $B(c\mathbf v,c\mathbf v)=c^2\,B(\mathbf v,\mathbf v)$. Khi $c$ là số thực thì không sao, vì $c^2$ không bao giờ âm, và cả việc đếm dấu cộng ở chuyện thứ tư đều dựa vào điều đó. Nhưng $i^2=-1$. Trên trường số phức, dấu cộng nào cũng xoay thành dấu trừ được, và quy tắc cũ không còn dùng để đo độ dài hay đếm dấu được nữa.

## Tấm gương cho chân trái

Alice nhìn mấy cái que. Khi Oliver xoay người, chân phải góp vào tích một góc, chân trái lại góp thêm đúng góc ấy một lần nữa. "Phải có một bên quay ngược lại mới được," cô nói. Giáo sư Abel cho cô mượn cái gương cạo râu.

Cô đặt gương nằm dọc theo đường từ trái sang phải. Que nào trên đĩa chỉ lên thì trong gương chỉ xuống. Vậy $i$ soi gương thành $-i$, $3+i$ thành $3-i$, còn số thực thì vẫn là nó. Số soi gương ấy là **số phức liên hợp** $\overline z$. Ở Chương 8, chính nó đã giúp ta đo độ dài bằng số phức: với $z=a+bi$ thì $\overline z\,z=a^2+b^2=|z|^2$, một số thực không bao giờ âm. Quy tắc mới là: soi gương các số bên trái trước, sau đó tính như cũ. Với $\mathbf v=(1;\ i)$, chân trái được tính là $(1;\ -i)$, và bốn tích là

$$1\cdot2\cdot1+1\cdot i\cdot i+(-i)(-i)\cdot1+(-i)\cdot2\cdot i=2-1-1+2=2.$$

| Dưới cả hai chân | Quy tắc cũ | Quy tắc mới |
|---|---:|---:|
| (1; 1) | 4 | 4 |
| (i; i) | -4 | 4 |
| (1 + i; 1 + i) | 8i | 8 |
| (1; i) | 0 | 2 |
| (1; -i) | 0 | 6 |

Bây giờ nếu cả hai mũi tên cùng nhân với $c$ thì số chỉ được nhân với $\overline c\,c=|c|^2$. Oliver quay tít như con vụ, kim vẫn ở số $4$.

![Hình 2. Hai chân cùng quay 35°. Trong gương, chân trái quay 35° về phía ngược lại, nên trong tích hai góc quay triệt tiêu nhau. Mũi tên nào cũng dài 1.](figs/02-vi.svg)

::: {.verse}
**Chân trái soi gương**

| Xoay người một góc phần tư,
| Đang là số bốn, thành trừ bốn ngay.
| Nền nhà nằm đó, không lay,
| Mà con số cũ đổi thay lạ thường.
|
| Đem chân bên trái soi gương:
| Hai chân hai hướng, hai đường ngược nhau.
| Dù quay nhanh chậm bao lâu,
| Kim nằm ở bốn, trước sau chẳng rời.
:::

## Chữ i đi đâu mất

Cột cuối của bảng không có chữ $i$ nào, trong khi trên tấm biển có tới hai. Chúng đi đâu? Hãy đặt $(2;\ 1+i)$ dưới cả hai chân. Đường chéo chính góp $2\cdot4+2\cdot2=12$, vì $|1+i|^2=2$. Hai tích còn lại là

$$2\cdot i\cdot(1+i)=-2+2i,\qquad(1-i)\cdot(-i)\cdot2=-2-2i.$$

Tích này là ảnh trong gương của tích kia. Tổng của chúng là $-4$, hai phần có $i$ triệt tiêu nhau, và máy chỉ $12-4=8$. Đây không phải chuyện may rủi. Ngay trên tấm biển, hai số nằm đối xứng qua đường chéo chính đã là ảnh trong gương của nhau, $i$ và $-i$, còn trên đường chéo là các số thực. Bởi vậy tích nào có $i$ cũng đến cùng với ảnh trong gương của mình.

![Hình 3. Hai tích nằm ngoài đường chéo chính, vẽ thành mũi tên. Chúng là ảnh trong gương của nhau, nên tổng nằm trên trục số thực.](figs/03-vi.svg)

Giờ thì có thể nói rõ ta đang có gì. Một **dạng Hermite** $H$ nhận hai mũi tên và cho một số phức. Nó tuyến tính ở chỗ bên phải, và khi hai mũi tên đổi chỗ thì số chỉ bị soi gương: $H(\mathbf v,\mathbf u)=\overline{H(\mathbf u,\mathbf v)}$. Tên gọi này lấy từ tên nhà toán học Charles Hermite.

Từ đó suy ra ngay hai điều. Khi hai mũi tên trùng nhau, số chỉ là ảnh trong gương của chính nó, nên $H(\mathbf v,\mathbf v)$ là số thực với mọi $\mathbf v$. Còn một thừa số ở bên trái thì khi đưa ra ngoài sẽ bị soi gương: $H(c\,\mathbf u,\mathbf v)=\overline c\,H(\mathbf u,\mathbf v)$. Vậy ở chỗ bên trái, dạng này không còn tuyến tính nữa mà là **tuyến tính liên hợp**, nhiều sách gọi là nửa tuyến tính. Các tích vô hướng ở Chương 8 chính là những dạng Hermite cho số dương với mọi mũi tên khác $\mathbf 0$.

Thế còn câu hỏi trên phiếu giao hàng? Chữ $i$ không phải ghi vào cột nào cả. Trong sổ chỉ có số chỉ của một mũi tên đo với chính nó. Chữ $i$ chỉ có thể hiện ra khi đo hai mũi tên khác nhau: ở đây $(1;\ 0)$ bên trái đo với $(0;\ 1)$ bên phải được $i$, đổi chân thì được $-i$.

Mà người nào chỉ có cuốn sổ trong tay cũng vẫn tìm lại được chữ $i$. Lần lượt đặt $(1;\ 1)$, $(i;\ 1)$, $(-1;\ 1)$ và $(-i;\ 1)$ dưới cả hai chân. Máy chỉ $4$, $6$, $4$ và $2$, toàn số thực. Nhân chúng với $1$, $i$, $-1$ và $-i$, cộng lại rồi lấy một phần tư:

$$\tfrac14\,(4+6i-4-2i)=i.$$

Đúng là số trên tấm biển. Vì sao được như thế? Hãy đặt $c\mathbf u+\mathbf v$ dưới cả hai chân, với $c$ là một trong bốn thừa số ấy, và viết $h$ thay cho $H(\mathbf u,\mathbf v)$. Số chỉ là $H(\mathbf u,\mathbf u)+H(\mathbf v,\mathbf v)+\overline c\,h+c\,\overline h$. Nhân với $c$ thì phần có $h$ thành đúng $h$, các phần khác đều mang thừa số $c$ hoặc $c^2$. Bốn giá trị của $c$ cộng lại bằng $0$, bốn bình phương của chúng cũng vậy. Chỉ còn lại $4h$. Vậy với hai mũi tên $\mathbf u$ và $\mathbf v$ bất kỳ, bốn số chỉ của $\mathbf u+\mathbf v$, $i\mathbf u+\mathbf v$, $-\mathbf u+\mathbf v$ và $-i\mathbf u+\mathbf v$ cho ta tìm lại $H(\mathbf u,\mathbf v)$.

## Bà thợ đếm lại từ đầu

Nếu lấy bộ thước khác thì tấm biển thay đổi ra sao? Như trong chuyện thứ nhất, cả hai mũi tên đều phải dịch sang thước mới, và lần này mũi tên bên trái còn phải soi gương. Vì thế ma trận $P^{\mathsf T}$ đứng bên trái cũng được soi gương từng số một, và ta viết nó là $P^*$ như ở Chương 8.

| Tấm biển của cái gì | Nhận vào | Khi đổi thước bằng $P$ |
|---|---|---|
| Máy chuyển | một mũi tên, cho một mũi tên | $P^{-1}AP$ |
| Dạng song tuyến tính | hai mũi tên | $P^{\mathsf T}AP$ |
| Dạng Hermite | hai mũi tên, bên trái soi gương | $P^*AP$ |

Thử với hai cây thước $(1;\ i)$ và $(1;\ -i)$. Theo bảng đầu tiên, chúng đo với chính mình được $2$ và $6$. Còn đo với nhau? Ta có $A\,(1;\ -i)=(3;\ -3i)$, mũi tên bên trái soi gương thành $(1;\ -i)$, nên được $1\cdot3+(-i)(-3i)=3-3=0$. Vậy

$$P=\begin{pmatrix}1&1\\i&-i\end{pmatrix},\qquad P^*AP=\begin{pmatrix}2&0\\0&6\end{pmatrix}.$$

Hai dấu cộng. Trong lúc đó bà thợ cũng đã dọn xong nền bằng cách ghép thành bình phương, chỉ khác là lần này các bình phương là bình phương của độ lớn. Dưới cả hai chân là $(x;\ y)$. Tấm biển cho $2|x|^2+2|y|^2$, tích $\overline x\cdot i\cdot y$ và ảnh trong gương của tích ấy. Muốn có tích này thì lấy một nửa của $i$: trong $2\,|x+\frac i2\,y|^2$ có $2\cdot\overline x\cdot\frac i2\,y=\overline x\cdot i\cdot y$ cùng với ảnh trong gương của nó, và ngoài $2|x|^2$ còn có $2\cdot\frac14|y|^2=\frac12|y|^2$. Trong $2|y|^2$ còn lại $\frac32|y|^2$, vậy số chỉ là

$$2\,\bigl|x+\tfrac i2\,y\bigr|^2+\tfrac32\,|y|^2.$$

Ở đây cây thước $(1;\ 0)$ đo với chính nó được $2$. Cây thước $(-\tfrac i2;\ 1)$ làm cho bình phương thứ nhất bằng $0$, và đo với chính nó được $\frac32$. Khác với $2$ và $6$, nhưng vẫn là hai dấu cộng. Dùng bộ thước nào thì số dấu cộng, số dấu trừ và số các số $0$ cũng như nhau: **luật quán tính Sylvester** ở đây lại đúng, và vẫn vì những lý do cũ. Kéo dài hay xoay một cây thước chỉ làm số chỉ của nó được nhân với $|c|^2$, nên không dấu trừ nào hóa thành dấu cộng. Còn giả sử có người đếm được nhiều dấu cộng hơn người khác. Khi ấy không gian của những cây thước mang dấu cộng của người này và không gian của những cây mang dấu trừ hay số $0$ của người kia quá lớn, không thể chỉ gặp nhau ở $\mathbf 0$. Chúng phải có chung một mũi tên khác. Theo không gian thứ nhất, số chỉ của nó lớn hơn $0$. Theo không gian thứ hai thì không thể như thế. Ta so lớn bé được vì các số chỉ ấy đều là số thực.

![Hình 4. Một dạng, ba bộ thước. Các tấm biển khác nhau, nhưng hai tấm đã dọn xong đều có hai dấu cộng.](figs/04-vi.svg)

Có cái nền nào mang dấu trừ không? Hãy lấy tấm biển $\begin{pmatrix}0&i\\-i&0\end{pmatrix}$. Cả hai cây thước đo với chính mình đều được $0$, nên chẳng có bình phương nào để bắt đầu. Ở chuyện thứ hai, ta đã lấy tổng hai cây thước để gỡ thế bí, nhưng ở đây $(1;\ 1)$ chỉ được $i-i=0$. Alice bèn xoay cây thước thứ hai một phần tư vòng rồi mới cộng. Lúc ấy $(1;\ i)$ đo với chính nó được $-2$, $(1;\ -i)$ được $2$, còn đo với nhau thì được $0$. Một dấu cộng, một dấu trừ.

![Hình 5. Số chỉ của (1; c) khi cái que c quay hết một vòng. Ở nền thứ nhất, nó luôn nằm giữa 2 và 6. Ở nền thứ hai, nó đi qua 0 và mang cả hai dấu.](figs/05-vi.svg)

## Hai máy đo trong một hộp

Giáo sư Abel tò mò, mở nắp cái máy đo Hermite nhỏ nhất, loại chỉ có một đĩa dưới mỗi chân. Quy tắc của nó là $H(u,v)=\overline u\,v$. Ông đặt $u=3+i$ bên trái và $v=1+i$ bên phải:

$$(3-i)(1+i)=3+3i-i-i^2=4+2i.$$

Bây giờ hãy quên mấy cái đĩa đi và coi hai cái que là hai mũi tên trong mặt phẳng, $(3;\ 1)$ và $(1;\ 1)$. Tích vô hướng của chúng là $3\cdot1+1\cdot1=4$. Diện tích có dấu của chúng, như trong chuyện vừa rồi, là $3\cdot1-1\cdot1=2$. Hóa ra hai máy đo cũ ngồi cả trong hộp: một máy ở phần thực, một máy ở phần ảo, tức là phần đi với $i$.

![Hình 6. Một số phức gồm hai số thực. Bên trái là tích vô hướng 4, bên phải là diện tích 2. Mũi tên nét đứt là u sau khi quay một phần tư vòng, tích vô hướng của nó với v bằng 2.](figs/06-vi.svg)

Mà cũng phải thế. Khi hai mũi tên đổi chỗ, số chỉ bị soi gương: phần thực không hay biết gì, còn phần ảo thì đổi dấu. Một mũi tên đo với chính nó thì phần ảo bằng $0$, vì số chỉ là số thực. Vậy với mọi dạng Hermite, phần thực là một dạng đối xứng và phần ảo là một dạng thay phiên. Hai dạng ấy còn liên hệ với nhau. Xoay $u$ một phần tư vòng được $iu=-1+3i$. Tích vô hướng của mũi tên này với $v$ là $-1+3=2$, đúng bằng diện tích. Máy đo thay phiên chính là máy đo đối xứng khi chân trái xoay thêm một phần tư vòng.

Tất cả những thứ này để làm gì? Trong vật lý nguyên tử, mỗi đại lượng đo được, chẳng hạn năng lượng, có một tấm biển Hermite. Trạng thái của một vật là một vector phức $\mathbf v$ có độ dài bằng $1$, và $H(\mathbf v,\mathbf v)$ là trung bình của nhiều lần đo ở trạng thái ấy. Số trung bình này phải là số thực, vì chẳng ai đọc được $4i$ trên một dụng cụ đo. Thiên nhiên có theo quy tắc ấy thật không? Các nhà vật lý đã đo và bảo là có. Ta tin họ.

## Con đường đã đi

![Hình 7. Nhờ tấm gương mà số chỉ là số thực, nên bà thợ đếm được dấu, và mỗi dạng Hermite chứa hai dạng thực.](figs/07-vi.svg)

Bà thợ dán một tờ giấy mới che cái lỗ thủng. Bà ghi "hai dấu cộng", xuống dòng ghi "một cộng, một trừ", rồi bắt Oliver xoay đủ ba vòng mới chịu tin nét mực của mình. Xong đâu đấy bà thu dọn thước, phấn và thước thủy.

Trên bàn ở phòng thí nghiệm, bà để lại một cái nền để tập: $x^2+4xy+y^2$. Theo sổ của bà thì nền này có một dấu cộng và một dấu trừ. Oliver không dám chê cách đếm của bà, nhưng cậu có hai bàn tay và cả một buổi chiều. Liệu cậu có tìm ra hai cây thước trực giao đối với cái nền này mà cây nào đo với chính nó cũng ra dấu cộng không?

## Bí mật toán học

> **Dạng Hermite:** trên không gian vector $V$ trên trường số phức, quy tắc $H$ cho một số phức với mỗi hai vector, tuyến tính ở chỗ thứ hai và có $H(\mathbf v,\mathbf u)=\overline{H(\mathbf u,\mathbf v)}$. Khi đó $H(\mathbf v,\mathbf v)$ là số thực và $H(c\,\mathbf u,\mathbf v)=\overline c\,H(\mathbf u,\mathbf v)$.
>
> **Ma trận:** với một cơ sở cho trước, các số của ma trận là $a_{jk}=H(\mathbf b_j,\mathbf b_k)$, và $A^*=A$. Đổi cơ sở bằng ma trận $P$ thì được $P^*AP$.
>
> **Luật quán tính:** nếu $V$ có số chiều hữu hạn thì tồn tại một cơ sở có $H(\mathbf b_j,\mathbf b_k)=0$ với $j\neq k$, còn mỗi $H(\mathbf b_k,\mathbf b_k)$ bằng $1$, $-1$ hoặc $0$. Số lần xuất hiện của mỗi giá trị không phụ thuộc vào cơ sở.
>
> **Phần thực và phần ảo:** $H=S+i\,\omega$, trong đó $S$ đối xứng, $\omega$ thay phiên, cả hai đều song tuyến tính trên trường số thực, và $\omega(\mathbf u,\mathbf v)=S(i\,\mathbf u,\mathbf v)$.

Dấu sao nghĩa là chuyển vị rồi lấy liên hợp. Số dấu cộng, số dấu trừ và số các số $0$ gộp lại vẫn gọi là ký số như trước: $(2;\ 0;\ 0)$ với cái nền đầu tiên của chuyện này, và $(1;\ 1;\ 0)$ với cái nền có đường chéo chính toàn số $0$. Dấu của các trị riêng của $A$ cũng cho cùng một kết quả: ở đây chúng là $1$ và $3$, hai dấu cộng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quy tắc cũ không dùng được | Xoay một phần tư vòng, $4$ thành $-4$ | Hiểu vì sao cần số liên hợp |
| Dạng Hermite | Tấm gương cho chân trái | Mỗi mũi tên đo với chính nó cho số thực |
| $P^*AP$ | Dịch cả hai, soi gương bên trái | Đổi thước |
| Quán tính | Có cộng, có trừ, không có $i$ | Phân loại các dạng Hermite |
| $S$ và $\omega$ | Hai máy đo trong một hộp | Tích vô hướng và diện tích trong một con số |

## Thử nghĩ xem

1. Một cái nền có tấm biển $\begin{pmatrix}1&2i\\-2i&1\end{pmatrix}$. Các mũi tên $(1;\ 1)$, $(1;\ i)$ và $(1;\ -i)$ đo với chính mình được bao nhiêu? Ký số là gì?
2. Tính $\overline u\,v$ với $u=1+2i$ và $v=3+i$. Bạn thấy tích vô hướng nào và diện tích nào?
3. Oliver nhặt được một tấm biển có $1$ và $i$ trên đường chéo chính, hai chỗ còn lại là số $0$. Nó có thể là tấm biển của một dạng Hermite không?

::: {.answers}
**Lời giải.** 1. $2$, $-2$ và $6$. Hai mũi tên sau đo với nhau được $0$, vì tấm biển biến $(1;\ -i)$ thành $(3;\ -3i)$, và $1\cdot3+(-i)(-3i)=0$. Vậy có một dấu cộng, một dấu trừ, ký số là $(1;\ 1;\ 0)$. 2. $(1-2i)(3+i)=5-5i$. Tích vô hướng của $(1;\ 2)$ và $(3;\ 1)$ là $5$. Diện tích của chúng là $1\cdot1-2\cdot3=-5$, mang dấu trừ vì phải rẽ sang phải. 3. Không. Cây thước thứ hai đo với chính nó sẽ được $i$, mà $i$ thì không phải ảnh trong gương của chính mình.
:::

## Ghi chú lịch sử

**Bị đuổi rồi được mời về.** Charles Hermite sinh ra đã có tật ở bàn chân phải nên đi lại khó khăn. Người ta kể rằng ông vẫn vui vẻ mỉm cười với tật ấy. Trong kỳ thi vào trường École Polytechnique, ông đỗ thứ sáu mươi tám. Học được một năm thì trường không cho học tiếp, vì cái chân. Nhiều người có tiếng nói đã đứng ra bênh vực, trường đành đổi ý, nhưng kèm những điều kiện mà Hermite không chấp nhận, và ông ra đi không có bằng của trường. Năm 1848, chính trường ấy mời ông về chấm thi tuyển sinh. Năm 1873, ông công bố chứng minh đầu tiên rằng số $e$ không phải là nghiệm của đa thức nào có hệ số nguyên. Những tấm biển bằng chính chuyển vị liên hợp của mình được cho là bắt nguồn từ một bài báo ông viết năm 1855.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Charles Hermite", và J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*

**Ma trận mà không biết là ma trận.** Năm 1925, Werner Heisenberg tìm ra một cách tính toán về nguyên tử. Trong đó có những đại lượng mà khi nhân với nhau thì thứ tự có ảnh hưởng, và ông không nghĩ đến ma trận. Max Born và Pascual Jordan ở Göttingen nhận ra đó chính là các ma trận. Năm 1926, cả ba cùng đứng tên một bài báo, và lý thuyết ấy được gọi là cơ học ma trận. Trong lý thuyết này, mỗi đại lượng đo được có một tấm biển mà chuyển vị rồi soi gương thì vẫn như cũ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Werner Karl Heisenberg", MacTutor.*
