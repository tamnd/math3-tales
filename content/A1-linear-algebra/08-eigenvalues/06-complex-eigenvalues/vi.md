---
title: Con mèo ra cổng thì quay ngang
form: 2
---

Con mèo Euclid chui vào cổng tròn, mặt hướng về đĩa sữa, và chui ra, mặt hướng vào tường. Nó ngắm bức tường một lúc, làm như đấy đúng là thứ nó muốn ngắm. Rồi nó vòng ra trước cổng, chui lần nữa, và bây giờ nó quay lưng về đĩa sữa. Đến lần thứ tư thì sữa lại ở ngay trước mũi, và nó uống với vẻ của một kẻ chưa bao giờ tính sai.

Mỗi cái cổng sau nhà ga đều mang một cái nhãn ghi một phương trình, và nghiệm của phương trình là những con số của cổng, tức là các trị riêng. Nhãn của cổng tròn ghi $\lambda^2+1=0$. Nó đòi một số mà bình phương lên thì được $-1$. Alice thử $1$, được $1$. Cô thử $-1$, cũng được $1$. Chẳng lẽ cái cổng không có con số nào? Mà nếu không có, sao Euclid cứ qua bốn lần là chắc chắn thấy lại đĩa sữa?

![Hình 1. Euclid nhìn từ trên xuống, trước khi qua cổng và sau một, hai, ba, bốn lần. Sữa luôn ở phía bắc, tường luôn ở phía tây.](figs/01-vi.svg)

::: {.verse}
**Euclid qua cổng tròn**

| Mèo ta bước vào cổng,
| Mắt chỉ nhìn sữa thôi.
| Sao ra ngoài lại trống,
| Chỉ có bức tường vôi?
|
| Lần hai, sữa sau lưng.
| Lần ba, tường sau gáy.
| Lần tư, mèo bỗng dừng:
| Sữa ngay kia, trông thấy.
|
| Mèo liếm sữa, thong dong,
| Như quan ngồi dự tiệc.
| Bốn lần thì tròn vòng,
| Ai hỏi, mèo giả điếc.
:::

## Không ai giữ được đường của mình

Cổng tròn quay mọi mũi tên sang trái một phần tư vòng. Bước về phía đông biến thành bước về phía bắc, bước về phía bắc biến thành bước về phía tây:

$$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad R\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}-y\\x\end{pmatrix}$$

Muốn là vector riêng thì vào theo đường thẳng nào phải ra theo đúng đường thẳng ấy. Quay một phần tư vòng rồi, không mũi tên nào làm được thế. Phương trình cũng nói vậy, vì bình phương của một số không bao giờ âm. Oliver ghi vào danh sách trị riêng hai chữ "không có" rồi gấp sổ lại. Với những con số cậu biết cho đến lúc ấy, cậu ghi đúng.

Bây giờ hãy xét hai lần qua cổng liền nhau. Hai lần là nửa vòng, mà quay nửa vòng thì mũi tên $\mathbf v$ nào cũng thành $-\mathbf v$. Việc này thì có con số hẳn hoi, dùng chung cho mọi mũi tên, là $-1$. Vậy qua cổng hai lần chính là số $-1$. Nếu qua cổng một lần cũng là một con số, thì con số ấy nhân hai lần liền phải thành $-1$. Cái nhãn đòi đúng điều đó.

## Một bước phía trên số $0$

Một số như thế nằm ở đâu? Hãy vẽ trục số quen thuộc và đặt ngón tay lên số $1$. Nhân với $-1$ thì ngón tay sang đến số $-1$. Ta có thể coi đó là một cú nhảy. Ta cũng có thể coi đó là nửa vòng quay quanh số $0$, và nửa vòng thì chia làm hai lượt được. Hết lượt đầu, ngón tay không còn ở trên trục số nữa. Nó ở phía trên số $0$ một bước. Con số ở chỗ ấy tên là $i$.

![Hình 2. Nhân với i là quay một phần tư vòng quanh số 0. Nhân hai lần thì từ 1 đến −1, nhân bốn lần thì về lại 1.](figs/02-vi.svg)

Từ $1$ quay một phần tư vòng thì đến $i$, thêm một phần tư vòng nữa thì đến $-1$, vậy $i^2=-1$. Chẳng có mẹo mực gì ở đây. Ta chỉ thôi bắt các con số phải đứng cả trên một đường thẳng. Một **số phức** $a+bi$ là một điểm trên mặt phẳng, đi sang phải $a$ bước rồi đi lên $b$ bước. Cứ tính như thường, gặp $i^2$ ở đâu thì viết $-1$ vào đó. Chẳng hạn $i\cdot(3+2i)=3i+2i^2=-2+3i$. Điểm $(3;2)$ đã sang $(-2;3)$, đúng là một phần tư vòng.

| Số lần qua cổng | Euclid nhìn về đâu | Con số cho đến lúc này |
|---:|---|---:|
| 0 | phía bắc, thấy sữa | $1$ |
| 1 | phía tây, thấy tường | $i$ |
| 2 | phía nam | $-1$ |
| 3 | phía đông | $-i$ |
| 4 | phía bắc, thấy sữa | $1$ |

Vậy là cái cổng có con số của nó. Thật ra phương trình có hai nghiệm, $i$ và $-i$, vì $(-i)^2$ cũng bằng $-1$.

## Hai mũi tên đổi chỗ cho nhau

Còn vector riêng là ai? Alice tìm một mũi tên $(x;y)$ sao cho $R(x;y)=i(x;y)$, tức là $-y=ix$ và $x=iy$. Cô chọn $x=1$ thì được $y=-i$. Thử lại thấy đúng:

$$R\begin{pmatrix}1\\-i\end{pmatrix}=\begin{pmatrix}i\\1\end{pmatrix}=i\begin{pmatrix}1\\-i\end{pmatrix}$$

Mũi tên có chữ $i$ bên trong là thứ gì? Lấy phấn vẽ nó lên sàn thì không được. Nhưng có thể tách nó ra thành hai mũi tên vẽ được bằng phấn, một mũi tên thường và một mũi tên đi kèm chữ $i$:

$$\begin{pmatrix}1\\-i\end{pmatrix}=\mathbf p+i\,\mathbf q,\qquad\mathbf p=\begin{pmatrix}1\\0\end{pmatrix},\quad\mathbf q=\begin{pmatrix}0\\-1\end{pmatrix}$$

Đem nhân với $i$ thì được $i\mathbf p-\mathbf q$. Vậy phương trình trên nói hai điều rất bình thường: cổng đưa $\mathbf p$ đến $-\mathbf q$, và đưa $\mathbf q$ đến $\mathbf p$. Hai mũi tên cứ thế nhường chỗ cho nhau. Một vector riêng phức là một cặp mũi tên thực đi liền với nhau. Hai mũi tên ấy tạo thành một mặt phẳng mà cỗ máy giữ nguyên, dù trong mặt phẳng đó nó không giữ một đường thẳng nào.

![Hình 3. Hai mũi tên thực nằm trong vector riêng phức. Qua cổng một lần, q đến đúng chỗ của p, còn p đến chỗ đối diện với q lúc trước.](figs/03-vi.svg)

Với số $-i$ thì cũng vậy, chỉ quay theo chiều ngược lại, và mũi tên là $(1;i)$. Hai trị riêng khác nhau nên hai vector riêng độc lập tuyến tính, vậy cái cổng chéo hóa được nếu ta cho phép dùng số phức. Đưa vào một mũi tên thực, nó được tách thành hai phần phức, và khi hai phần ấy ghép lại thì mọi thứ có chữ $i$ đều triệt tiêu. Mũi tên đi ra là mũi tên thực.

## Những cái cổng vừa quay vừa kéo giãn

Trong thị trấn còn mấy cái cổng tròn nữa, có cái làm người ta to ra hay nhỏ đi. Chúng có dạng sau, với hai số thực $a$ và $b$:

$$C=\begin{pmatrix}a&-b\\b&a\end{pmatrix},\qquad\lambda=a\pm bi$$

Mũi tên $(1;0)$ đi đến $(a;b)$, đúng chỗ của số $a+bi$ trên mặt phẳng. Khoảng cách từ đó đến số $0$ là $r=\sqrt{a^2+b^2}$, gọi là **môđun** của số phức. Góc hợp với tia đi từ $0$ qua $1$ là $\theta$. Mũi tên $(0;1)$ đi đến $(-b;a)$, tức là $(a;b)$ quay thêm một phần tư vòng. Vậy hai mũi tên ngắn ấy vẫn vuông góc và vẫn dài bằng nhau. Cả hình vuông giữa chúng quay đi một góc $\theta$ và to ra $r$ lần mà không méo, nên mũi tên nào cũng quay và dài ra như thế.

| Cổng | Trị riêng | $r$ | $\theta$ | Độ dài 1 sau tám lần qua cổng |
|---|---|---:|---:|---:|
| Cổng làm to | $1\pm i$ | 1,414 | 45° | 16 |
| Đu quay | $0{,}8\pm0{,}6i$ | 1 | 36,9° | 1 |
| Cổng làm nhỏ | $0{,}6\pm0{,}6i$ | 0,849 | 45° | 0,27 |

![Hình 4. Đường đi của mũi tên (1; 0) qua ba cái cổng. Nó xoáy ra ngoài khi r lớn hơn 1, xoáy vào trong khi r nhỏ hơn 1, và ở mãi trên đường tròn khi r bằng 1. Đường tròn nét đứt có bán kính 1, nên hình bên trái được vẽ thu nhỏ rất nhiều.](figs/04-vi.svg)

Oliver cứ tưởng hễ trị riêng là số phức thì cỗ máy đưa ta đi vòng tròn. Chỉ khi $r=1$ mới thế. Người ta mời Euclid chui qua cổng làm nhỏ, bên kia để sẵn một con cá, nhưng nó từ chối.

## Lúc nào cũng có đôi

Vì sao có $a+bi$ là lại có $a-bi$? Hãy xem cổng làm to. Nhãn của nó ghi $\lambda^2-2\lambda+2=0$. Thay $1+i$ vào thì được $2i-2-2i+2=0$. Thay $1-i$ vào thì được đúng dòng ấy, chỉ có mỗi $i$ đổi thành $-i$, tức là $-2i-2+2i+2$, và cũng bằng $0$. Cỗ máy thực nào cũng thế. Nhãn của nó chỉ có số thực, còn khi tính ta chỉ dùng đến $i^2=-1$, mà $-i$ cũng có tính chất ấy. Vậy nếu $a+bi$ là nghiệm thì ảnh của nó trong gương, $a-bi$, cũng là nghiệm. Hai số ấy gọi là hai số phức liên hợp.

![Hình 5. Trị riêng của ba cái cổng. Số nào cũng có người anh em sinh đôi ở bên dưới trục số, và đường tròn nét đứt ngăn đôi vùng làm to với vùng làm nhỏ.](figs/05-vi.svg)

Từ đó suy ra hai điều. Nếu cỗ máy có hai hàng thì tổng của cặp số là $2a$, tích là $a^2+b^2$, nên cứ xem vết và định thức là tìm được cả hai. Còn nếu số hàng là số lẻ thì xếp cặp thế nào cũng không hết. Ít nhất một trị riêng phải đứng một mình, và nó là số thực. Vì thế mọi phép quay trong không gian đều có trục. Hãy quay quả bóng một phần tư vòng. Ma trận có ba hàng, nên ít nhất một trị riêng là số thực. Nhân cả ba trị riêng thì được định thức. Với phép quay, định thức là $1$, vì thể tích không đổi và không có gì biến thành ảnh trong gương. Cặp số phức có tích $a^2+b^2=1$, vì độ dài không đổi. Vậy trị riêng thứ ba là $1$, và đường thẳng của nó là trục quay: mũi tên nào trên đó cũng nằm yên. Quay góc khác thì cũng vậy. Khi quay nửa vòng, cặp ấy là $-1$ và $-1$, tích vẫn bằng $1$.

Lại thêm một điều nữa: từ nay không trị riêng nào bị thiếu. Dùng số phức thì cỗ máy $n$ hàng nào cũng có đúng $n$ trị riêng, miễn là nghiệm kép được tính hai lần. Chứng minh điều này là chuyện của một cuốn sách khác.

## Một phép quay cải trang

Không phải cỗ máy quay nào trông cũng giống $C$. Cỗ máy này chỉ có mấy số nguyên nhỏ, chẳng thấy bóng dáng đường tròn nào:

$$L=\begin{pmatrix}1&-2\\1&-1\end{pmatrix}$$

Vết của nó là $0$, định thức là $-1+2=1$, nên nhãn ghi $\lambda^2+1=0$, y như nhãn của cổng tròn. Hãy đi theo mũi tên $(1;0)$. Nó sang $(1;1)$, rồi $(-1;0)$, rồi $(-1;-1)$, và sau bốn lần thì về đến nhà.

![Hình 6. Cỗ máy L đưa mũi tên (1; 0) đi một vòng trong bốn lần. Đường đi là một đường tròn bị kéo xiên.](figs/06-vi.svg)

Nó chính là cổng tròn nhìn qua một ô kính méo. Cỗ máy thực hai hàng nào có cặp trị riêng phức cũng thế cả: chọn đúng hai mũi tên để mô tả thì thấy nó quay một góc $\theta$ và kéo giãn $r$ lần.

## Chiếc xích đu dừng dần

Một vật đung đưa nhè nhẹ là một cỗ máy loại này. Chiếc xích đu có vị trí và có tốc độ. Ở điểm thấp nhất, tốc độ lớn nhất mà độ lệch bằng $0$. Lát sau, độ lệch lớn nhất mà tốc độ bằng $0$. Vậy cặp (vị trí; tốc độ) cứ quay vòng vòng, và vì không khí cản lại, nó cũng nhỏ dần. Giả sử với đơn vị đo chọn cho tiện, mỗi giây cặp số ấy đi qua một cỗ máy có trị riêng $\pm0{,}95i$. Thế thì mỗi giây là một phần tư vòng, đu qua đu lại đủ một lượt mất bốn giây, và sau lượt ấy xích đu chỉ còn lên xa bằng $0{,}95^4\approx0{,}81$ lần lúc trước.

![Hình 7. Độ lệch của xích đu theo từng giây. Góc quay cho biết một lượt đu mất bao lâu, môđun cho biết nó tắt nhanh hay chậm.](figs/07-vi.svg)

Dây đàn ghi-ta cũng vậy, chỉ nhanh hơn nhiều. Ở đó, góc quay quyết định nốt cao hay thấp, còn môđun quyết định tiếng ngân dài hay ngắn. Người xây cầu cũng tính những cặp số như thế, và canh sao cho không môđun nào lớn hơn $1$.

## Con đường đã đi

![Hình 8. Phải làm gì khi nhãn không có nghiệm thực.](figs/08-vi.svg)

Oliver mở sổ ra, gạch hai chữ "không có" và viết "$i$ và $-i$". Trên trụ cổng, ngang tầm một con mèo, có ai đã khắc mấy dòng:

::: {.verse}
**Lời của cái cổng**

| Tìm ta trên trục, ích gì?
|     Hai lần qua cổng, mặt thì ra sau.
| Một lần là nửa, ở đâu?
|     Số $i$ đứng đó, trên đầu số không.
| Trừ $i$ ở dưới, soi chung,
|     Máy toàn số thực thì cùng có đôi.
| Góc cho biết nhịp quay rồi,
|     Môđun hơn một thì người to ra.
| Kém thì mỗi bước một nhòa,
|     Bằng thì quay mãi, chẳng già, chẳng non.
:::

Vậy là cái cổng có những con số của nó. Chúng chỉ không nằm trên trục số, và vì $i^4=1$ nên cứ bốn lần là Euclid có sữa. Một bác nông dân tên Edmund đứng đợi sau con mèo từ nãy, tay kẹp cuốn sổ. Bác kể rằng lúc đầu bác chỉ có một đôi thỏ, còn bây giờ có bao nhiêu thì bác không dám chắc. Ở đây có cỗ máy nào tính được sang năm bác sẽ có mấy đôi không?

## Bí mật toán học

> **Số phức** là số có dạng $a+bi$, với $a$, $b$ là số thực và $i^2=-1$. **Môđun** của nó là $r=\sqrt{a^2+b^2}$.
>
> **Quay và kéo giãn:** ma trận $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ có các trị riêng $a\pm bi$, với các vector riêng $(1;\mp i)$. Nó quay một góc $\theta$, là góc của $a+bi$, và kéo giãn $r$ lần.
>
> **Có đôi:** nếu $a+bi$ là trị riêng của một ma trận thực thì $a-bi$ cũng vậy. Ma trận thực có số hàng lẻ thì có ít nhất một trị riêng thực.
>
> **Đếm:** ma trận cỡ $n\times n$ có đúng $n$ trị riêng phức, tính cả bội.

Dấu $\pm$ nghĩa là có hai số, một số lấy dấu cộng, một số lấy dấu trừ. Trong $(1;\mp i)$ thì thứ tự dấu ngược lại: mũi tên $(1;-i)$ đi với $a+bi$, mũi tên $(1;i)$ đi với $a-bi$. Thứ tự này khi và chỉ khi $b$ khác $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không có vector riêng thực | Euclid không bao giờ ra thẳng | Nhận ra một cỗ máy biết quay |
| $i^2=-1$ | Một nửa của nửa vòng | Đặt được con số cho phép quay |
| Vector riêng phức | Hai mũi tên đổi chỗ cho nhau | Tìm mặt phẳng mà cỗ máy quay trong đó |
| $r$ và $\theta$ | Ba đường xoáy | Biết nó lớn lên, giữ nguyên hay tắt dần |
| $a+bi$ đi với $a-bi$ | Cặp sinh đôi trên và dưới trục số | Tìm một số thì có luôn số kia |
| Số hàng lẻ | Trục của quả bóng | Chắc chắn có một trị riêng thực |
| Dao động | Chiếc xích đu trong vườn | Đọc nhịp và độ tắt từ một con số |

## Thử nghĩ xem

1. Một cái cổng có ma trận $\begin{pmatrix}3&-2\\4&-1\end{pmatrix}$. Hãy tìm các trị riêng từ vết và định thức. Mũi tên sẽ xoáy ra hay xoáy vào?
2. Qua cổng có trị riêng $1\pm i$ mấy lần thì mũi tên lại chỉ đúng hướng cũ, và lúc ấy nó dài bao nhiêu?
3. Một ma trận thực hai hàng có định thức âm thì có thể có trị riêng phức mà không phải số thực không?

::: {.answers}
**Lời giải.** 1. Vết là $2$, định thức là $-3+8=5$, nên $a=1$ và $a^2+b^2=5$, suy ra trị riêng là $1\pm2i$. Môđun là $\sqrt5\approx2{,}24$, lớn hơn $1$, nên mũi tên xoáy ra. 2. Tám lần, vì $8\cdot45°=360°$. Lúc ấy nó dài gấp $(\sqrt2)^8=16$ lần. 3. Không. Tích của một cặp là $a^2+b^2$, không bao giờ âm. Vậy định thức âm thì cả hai trị riêng đều là số thực.
:::

## Ghi chú lịch sử

**Người đo đất tìm ra chỗ của số i.** Caspar Wessel là người Na Uy, làm nghề đo đất và vẽ bản đồ cho Viện Hàn lâm Đan Mạch. Cả đời ông viết đúng một bài báo toán. Bài được đọc trước Viện ngày 10 tháng 3 năm 1797, mà không phải do ông đọc, vì ông không phải là viện sĩ, rồi được in năm 1799. Trong đó lần đầu tiên số phức có một ý nghĩa hình học. Năm 1806, Jean Robert Argand tìm lại được ý ấy, và vì người ta đọc bài của Argand nên mặt phẳng số phức mang tên ông này. Mãi đến năm 1895 mới có người để ý đến bài của Wessel. Vậy là cái bậc phía trên số $0$ đã được vẽ ra gần một trăm năm mà chẳng ai cảm ơn ông, người đã đến được đó nhờ nghề đo đất.

*Nguồn: MacTutor, "Caspar Wessel".*
