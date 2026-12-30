---
title: Thế giới chỉ thiếu một điểm
form: 2
quote: "Ruy băng không có đầu nào cả, nên tớ đành buộc hai đầu ở chỗ khác."
by: "Oliver, tay vẫn còn kéo"
---

Cư dân của đường thẳng vô tận gửi đến một tấm bưu thiếp. "Thưa ông, nhà tôi quá dài so với vali của ông. Vậy ít ra tôi có được mang hành lý xách tay không?" Tấm bưu thiếp nằm trên một dải ruy băng chạy xuyên qua cả thư viện, thò ra ngoài cửa sổ phía đông và cửa sổ phía tây, rồi cả hai phía cứ thế đi mãi không dứt. Dải ruy băng này là đường thẳng của mọi con số, và người viết thư sống trên đó, ở đúng số $3$.

Cả đường thẳng thì không xếp được, vì trên đó con mọt sách có thể chạy trốn với những miếng cắn $1,2,3$, cứ thế mãi. Nhưng người ấy đâu có xin cả đường thẳng. Ông ta chỉ muốn một đoạn quanh nhà mình, vừa vào được vali, vừa còn chút chỗ trống ở mỗi bên. Ông Bernard nhẩm tính rồi cắt lấy đoạn từ $2$ đến $4$ có đủ hai đầu. Đó là sợi dây đủ hai đầu nên compact, và khoảng mở giữa $2$ và $4$ nằm trong đó, với người ấy ở chính giữa.

Quy tắc hành lý xách tay là như vậy. Điểm $p$ có hành lý xách tay nếu có một tập mở $U$ và một tập compact $K$ sao cho $p$ thuộc $U$ và $U$ nằm trong $K$. Tập mở cho chỗ trống, tập compact cho cái vali. **Thế giới mà mỗi điểm đều có hành lý xách tay gọi là compact địa phương.**

| Thế giới | Compact? | Hành lý xách tay của một cư dân |
|---|---|---|
| Đường thẳng vô tận | không | $1000$ mang đoạn từ $999$ đến $1001$ |
| Mặt phẳng | không | Một hình tròn có cả viền, điểm ấy ở giữa |
| Sợi dây mất hai đầu | không | $0{,}01$ mang đoạn từ $0{,}005$ đến $0{,}015$ |
| Con phố mà mỗi nhà có một tấm thảm riêng | không | Mỗi nhà chỉ mang chính mình |
| Sợi dây đủ hai đầu | có | Ai cũng mang cả sợi dây |

Ở dòng thứ ba, cư dân của $0{,}01$ phải tránh xa cái đầu dây đã mất. Đoạn từ chỗ ấy đến $0{,}015$ thì đủ ngắn đấy, nhưng không compact. Ở dòng cuối, cả sợi dây vừa là tập mở vừa là tập compact, vì toàn bộ một thế giới bao giờ cũng là tập mở của chính nó. Nhờ vậy hai đầu dây cũng có chỗ trống.

![Hình 1. Dải ruy băng thò ra ngoài hai cửa sổ. Cư dân của số 3 có hành lý xách tay là đoạn đóng từ 2 đến 4, hai bên đều còn chỗ trống.](figs/01-vi.svg)

## Dân tộc có lỗ thủng trong mọi túi áo

Giờ thì ai cũng muốn có hành lý xách tay, và có một dân tộc không được món nào. Họ sống cũng trên đường thẳng ấy, nhưng chỉ ở các phân số, mà sách gọi là số hữu tỉ và viết cả thế giới ấy là $\mathbb Q$. Vậy $\frac75$ là một cư dân, còn $\sqrt2$ là một lỗ thủng.

Hãy lấy cư dân $1{,}4$ và một đoạn bất kỳ còn chừa chút chỗ trống quanh nơi ấy, ngắn bao nhiêu cũng được. Trong chỗ trống này có một lỗ thủng, vì giữa hai phân số khác nhau $a$ và $b$ lúc nào cũng có lỗ, chẳng hạn $a+\frac{b-a}{\sqrt2}$. Nếu đó là phân số thì $\sqrt2$ cũng thành phân số mất. Con mọt cắn ở những phân số càng lúc càng gần cái lỗ. Với lỗ $\sqrt2$ thì đó là $1{,}4$, rồi $1{,}41$, rồi $1{,}414$, rồi $1{,}4142$. Trên cả đường thẳng, các miếng cắn đi tới $\sqrt2$. Trong thế giới phân số, chúng không đi tới đâu cả, và có chọn bớt cách nào cũng thế thôi. Vậy đoạn ấy không compact. Mọi cư dân khác và mọi đoạn khác cũng thế, nên **thế giới phân số không compact địa phương**, ở bất kỳ điểm nào.

![Hình 2. Những miếng cắn ở các phân số khép dần về phía một lỗ thủng. Trong thế giới phân số, chúng không đi tới đâu cả.](figs/02-vi.svg)

## Nút thắt ở hai đầu không hề có

Theo ý Oliver, ai chịu thua rồi mới phải dùng đến hành lý xách tay. Cậu nắm lấy ruy băng ở cửa sổ phía đông, nắm lấy ruy băng ở cửa sổ phía tây, rồi tuyên bố sẽ buộc hai đầu vào nhau. Alice nhắc rằng ruy băng không có đầu nào cả. "Thế thì chẳng ai bảo được là buộc nhầm đầu," Oliver nói, rồi kéo.

Cậu kéo một hồi lâu. Kéo vào hết mét này lại còn mét khác. Nhưng trong điều cậu muốn có một ý hay, và Giáo sư Abel ghi lại trước khi Oliver kịp làm rối tung. Muốn buộc hai đầu thì không cần thêm ruy băng, chỉ cần **thêm một điểm**. Ta gọi điểm ấy là nút thắt và viết là $\infty$. Nút thắt không nằm ở chỗ nào trên ruy băng, phía đông không, phía tây cũng không.

Một điểm mới thì chưa thuộc về thế giới nào cả, chừng nào chưa ai nói những tấm thảm nào phủ lên điểm ấy. Vậy quy tắc là thế này. Các tấm thảm cũ giữ nguyên. Một tấm thảm phủ lên nút thắt phải chứa nút thắt và **chỉ được để hở một phần đóng và compact** của thế giới cũ. Chẳng hạn "tất cả những gì ở ngoài đoạn từ $-10$ đến $10$, cùng với nút thắt" là một tấm thảm như vậy. Trong thế giới Hausdorff, phần nào compact thì vốn đã đóng. Còn ở chỗ có những hàng xóm như anh em nhà Nought thì chưa chắc, nên quy tắc phải nói đủ hai chữ.

Hãy xem chuyện gì đã xảy ra với con mọt. Chú ta chạy trốn với những miếng cắn $1,2,3$, cứ thế mãi. Bạn trải tấm thảm nào lên nút thắt cũng vậy, tấm ấy chỉ để hở một phần có chỗ kết thúc, và sớm muộn con mọt cũng vượt qua. Vậy các miếng cắn có đi tới một nơi, chính là nút thắt. Những miếng cắn $-1,-2,-3$ cũng đi tới đó, và $1,-2,3,-4$, cứ thế tiếp, cũng đi tới đó. Cái nơi người ta chạy trốn về đã thành một nơi thật.

![Hình 3. Tấm thảm phủ nút thắt trùm lên tất cả những gì ở ngoài đoạn từ -10 đến 10. Ai chạy trốn, sang đông hay sang tây, cũng đi vào dưới tấm thảm này.](figs/03-vi.svg)

::: {.verse}
**Kẻ chạy trốn**

| Tôi chạy khỏi nhà tôi,
| Chạy qua làng qua chợ,
| Chạy đến khi hết thở,
| Số đã cao ngất trời.
|
| Em tôi chạy phía tây,
| Tôi thì sang hướng khác,
| Càng xa càng ngơ ngác,
| Chắc chỉ mình tôi đây.
|
| Tới nút thắt, nằm dài,
| Quay sang nhìn bên cạnh:
| Em tôi, miệng ngậm bánh,
| Đang ngồi thở bằng tai.
:::

## Vì sao thế giới mới xếp được

Cứ để ông khách mang thảm tới. Trong đó phải có một tấm phủ lên nút thắt, vì nút thắt cũng đòi được phủ. Giữ tấm này lại. Tấm ấy chỉ để hở một phần compact, và với một phần compact thì vài tấm trong số còn lại là đủ. Xong: **thế giới cũ thêm nút thắt là compact.**

Ta thử đếm một lần cho rõ. Giả sử tấm thảm phủ nút thắt để hở đoạn từ $-10$ đến $10$, còn các tấm khác là những khoảng mở dài $3$ nằm ở khắp nơi. Tám tấm, nếu mỗi tấm đè lên tấm trước $\frac12$, phủ kín đoạn này, thêm tấm phủ nút thắt là chín. Tất cả những gì ở phía đông số $10$ và phía tây số $-10$, dù xa một triệu hay một triệu triệu, chỉ một tấm là phủ hết. Đây không phải mẹo của riêng bộ thảm này. Bộ nào cũng có một tấm phủ lên nút thắt.

Ông Bernard đọc câu ấy hai lần. Rồi ông lấy danh sách chờ ra, gạch tên đường thẳng vô tận, cái tên đã nằm đó bốn mươi năm chỉ vì một điểm.

## Ngọn đèn trên đỉnh chiếc vòng

Thế thế giới mới trông ra sao? Hãy dựng một chiếc vòng bán kính $1$, tâm đặt ở số $0$ của đường thẳng, để đường thẳng chạy ngang qua vòng. Trên đỉnh vòng treo một ngọn đèn. Có một hạt cườm xâu trên vòng, và đường kẻ thẳng qua đèn và hạt cườm cắt đường thẳng của các con số tại đúng một chỗ $t$. Đó là chỗ của hạt cườm. Hạt ở nửa trên của vòng thì $t$ nằm xa hơn hạt, hạt ở nửa dưới thì từ đèn đi xuống ta gặp $t$ trước.

| Chỗ $t$ trên đường thẳng | Hạt cườm trên vòng, ngang và cao |
|---:|---|
| $0$ | $(0;-1)$, điểm thấp nhất |
| $1$ | $(1;0)$ |
| $2$ | $(0{,}8;\ 0{,}6)$ |
| $3$ | $(0{,}6;\ 0{,}8)$ |
| $10$ | khoảng $(0{,}198;\ 0{,}980)$ |
| $-10$ | khoảng $(-0{,}198;\ 0{,}980)$ |

Có thể thử lại từng dòng. Từ đèn đến chỗ $2$ phải đi ngang $2$ và xuống $1$. Hạt cườm ở ngang $0{,}8$ và xuống $0{,}4$, vậy hạt nằm trên đường ấy, còn $0{,}8^2+0{,}6^2=1$ cho biết hạt nằm trên vòng.

Mỗi con số có hạt cườm của mình, và mỗi hạt cườm có con số của mình. Chỉ có đúng chỗ ngọn đèn là không ứng với số nào. Chỗ $t$ chạy càng xa, về phía nào cũng vậy, thì hạt cườm càng tới gần đèn. Vậy ngọn đèn là nút thắt, và một cung nhỏ mở phủ lên đèn là tấm thảm chỉ để hở một đoạn đường thẳng có đủ hai đầu. **Đường thẳng vô tận thêm một điểm thành một đường tròn.**

![Hình 4. Ngọn đèn trên đỉnh chiếc vòng. Chỗ trên đường thẳng càng xa thì hạt cườm càng tới gần đèn.](figs/04-vi.svg)

Xoay hình vẽ quanh trục đứng, chiếc vòng thành quả cầu còn đường thẳng thành mặt phẳng. Vậy cả mặt phẳng vô tận, thêm một điểm nữa, là mặt của một quả cầu. Những thế giới khác cũng nhận nút thắt theo cách ấy.

| Thế giới | Khi thêm một điểm |
|---|---|
| Đường thẳng vô tận | Một đường tròn |
| Mặt phẳng | Mặt của quả cầu |
| Sợi dây mất hai đầu | Cũng là một đường tròn |
| Sợi dây chỉ còn một đầu | Sợi dây đủ hai đầu |
| Con phố mà mỗi nhà có một tấm thảm riêng | Những ngôi nhà ở $1,\frac12,\frac13,\frac14$, cứ thế tiếp, với nút thắt ở $0$ |

![Hình 5. Bốn thế giới và những gì chúng trở thành khi thêm một điểm. Nút thắt màu cam.](figs/05-vi.svg)

## Khi nút thắt buộc không khéo

Bây giờ Oliver muốn tặng mỗi người một nút thắt. Lý lẽ bên trên không cấm, vì với thế giới nào cũng dùng được. Nhưng xếp được vào vali rồi, nút thắt vẫn có thể gây chuyện. Các phân số thêm một nút thắt thì cũng compact. Có điều không phân số nào giữ được khoảng cách với nút thắt: một tấm thảm phủ $1{,}4$ và một tấm phủ nút thắt bao giờ cũng có chỗ chồng lên nhau. Bởi nếu không chồng thì tấm phủ $1{,}4$ nằm gọn trong phần để hở, mà phần ấy compact, vậy thành ra hành lý xách tay. Các phân số thì làm gì có. Nút thắt và $1{,}4$ giống như anh em nhà Nought, không có hai ngọn đèn nào tách nổi.

Có hành lý xách tay thì mọi sự êm đẹp. Điểm $p$ lấy tập mở $U$ của mình, nút thắt lấy tất cả những gì ở ngoài $K$, và hai tấm không chồng lên nhau. Vậy **thế giới mới là Hausdorff khi và chỉ khi thế giới cũ là Hausdorff và compact địa phương.**

Có cách nào khác để chọn thảm cho nút thắt mà thế giới mới vẫn compact và Hausdorff không? Không. Tấm phủ nút thắt nào cũng để hở một phần đóng của thế giới compact, nên phần hở ấy compact. Ngoài ra không được để hở gì khác. Bây giờ lấy một phần compact bất kỳ của thế giới cũ. Trong thế giới Hausdorff, phần ấy đóng, nên tất cả những gì ở ngoài là tập mở, và đó là một tấm thảm phủ nút thắt. Vậy phần compact nào cũng được phép để hở. Đó đúng là quy tắc của ta, không có quy tắc nào khác.

Lại có thêm một vị khách bấm chuông, sợi dây đủ hai đầu, và cũng xin một nút thắt. Xin thì được. Nhưng sợi dây này vốn đã compact, nên tấm thảm phủ nút thắt được phép để hở cả sợi dây. Nút thắt ở một mình trên tấm thảm riêng, chẳng ai lại gần.

![Hình 6. Ba nút thắt. Trên đường thẳng thì buộc khéo. Giữa các phân số, tấm phủ nút thắt có thể để hở vài chỗ lẻ nhưng không để hở được cả một đoạn, nên gặp mọi tấm phủ 1,4. Cạnh sợi dây đủ hai đầu thì nút thắt ở một mình.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ hành lý xách tay đến chiếc vòng.](figs/07-vi.svg)

Thêm một điểm thì thế giới nào cũng xếp được trọn vẹn. Điểm ấy cho biết ta tới đâu khi đã bỏ lại sau lưng mọi phần compact. Còn điểm ấy có giữ được khoảng cách với những điểm khác hay không thì phải hỏi hành lý xách tay.

::: {.verse}
**Nút thắt**

| Vali chẳng đựng nổi nhà,
| Chỉ vì một điểm, thế mà lao đao.
| Treo đèn trên đỉnh vòng cao,
| Đường xa vạn dặm cuốn vào thành khuyên.
| Đông tây hai ngả nối liền,
| Gặp nhau ở điểm thần tiên trên không.
| Ai khen nhà rộng mênh mông,
| Giơ tay khoe chiếc nhẫn đồng, thế thôi.
:::

Thế là cư dân của đường thẳng lên đường, đeo cả thế giới của mình trên ngón tay. Ở cửa khẩu, người ta hỏi ông ta đã dùng cỗ máy gì mà làm cho nhỏ được đến vậy. Ông ta bảo chẳng dùng cỗ máy nào. Nhưng câu hỏi vẫn đi theo ông. Mỗi cỗ máy đưa một thế giới sang một thế giới khác. Kẻ chạy trốn ở bên này có khi lại đứng yên ở bên kia. Một cỗ máy có tôn trọng nút thắt không?

## Bí mật toán học

> **Compact địa phương.** Không gian $X$ là compact địa phương nếu với mỗi điểm $p$ có một tập mở $U$ và một tập compact $K$ sao cho $p\in U\subseteq K$.
>
> **Thêm một điểm.** Gọi $X^*$ là $X$ thêm một điểm mới $\infty$. Các tập mở của $X^*$ là các tập mở của $X$ và mọi tập $X^*\setminus C$, trong đó $C$ là một phần đóng và compact của $X$. Khi đó $X^*$ compact. Không gian này là Hausdorff khi và chỉ khi $X$ là Hausdorff và compact địa phương, và lúc ấy đây là cách duy nhất để thêm một điểm mà được một không gian compact Hausdorff.
>
> **Ngọn đèn.** Chỗ $t$ của đường thẳng ứng với điểm $\left(\dfrac{2t}{t^2+1};\ \dfrac{t^2-1}{t^2+1}\right)$ của đường tròn. Vậy đường thẳng thêm một điểm cho đường tròn, và cũng theo cách ấy mặt phẳng thêm một điểm cho mặt cầu.

Dấu $\setminus$ đọc là "bỏ đi". Vậy $X^*\setminus C$ là thế giới mới bỏ đi phần $C$, và đó là một tấm thảm phủ nút thắt. Không gian $X^*$ gọi là compact hóa một điểm của $X$.

## Sổ tay của Alice

| Ý | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Compact địa phương | Hành lý xách tay còn chỗ trống mỗi bên | Dùng những phần compact trong một thế giới không compact |
| Các phân số | Lỗ thủng trong mọi túi áo | Thấy rằng đoạn ngắn vẫn có thể vô dụng |
| Điểm $\infty$ | Nút thắt ở hai đầu không hề có | Nói về "xa vô tận" như về một nơi thật |
| Tấm thảm phủ nút thắt | Chỉ để hở một phần compact | Xếp một thế giới vô tận |
| Đường thẳng thêm một điểm | Ngọn đèn trên đỉnh vòng | Nhìn đường thẳng vô tận như một đường tròn |
| Hausdorff hay không | Nút thắt biết giữ khoảng cách | Biết khi nào thế giới mới dùng tốt |

## Thử nghĩ xem

1. Hãy tìm hành lý xách tay cho cư dân $0{,}001$ của sợi dây mất hai đầu.
2. Hai đường thẳng vô tận rời nhau hợp thành một thế giới. Thêm một điểm thì thế giới ấy trông ra sao?
3. Trong thế giới có nút thắt, các miếng cắn $1,\frac12,3,\frac14,5,\frac16$, cứ thế tiếp, đi tới đâu? Hãy nhìn cách một miếng một.

::: {.answers}
**Lời giải.** 1. Chẳng hạn đoạn đóng từ $0{,}0005$ đến $0{,}002$, với khoảng mở ở giữa làm chỗ trống. Đoạn đóng nào tránh xa $0$ và $1$ mà có $0{,}001$ ở bên trong cũng được. 2. Giống hình số tám. Mỗi đường thẳng thành một chiếc vòng, và hai chiếc vòng chung nhau nút thắt. 3. Gộp tất cả thì không đi tới đâu. Các miếng $1,3,5$, cứ thế tiếp, đi tới nút thắt, còn các miếng $\frac12,\frac14,\frac16$, cứ thế tiếp, đi tới $0$.
:::

## Ghi chú lịch sử

**Đường cong không có điểm dừng.** John Wallis là người đầu tiên dùng dấu $\infty$, trong một cuốn sách về các đường conic năm 1655. Ông chọn dấu ấy vì đó là hình một đường cong có thể tô đi tô lại vô số lần. Vậy chính cái dấu cũng là một dải ruy băng quay về nút thắt của mình.

*Nguồn: J J O'Connor và E F Robertson, "John Wallis", MacTutor History of Mathematics Archive.*

**Ngọn đèn đã cũ.** Ptolemy, người quan sát bầu trời ở Alexandria từ năm 127 đến năm 141, viết một cuốn sách tên là Planisphaerium. Trong đó ông đưa mặt cầu của bầu trời lên mặt phẳng xích đạo bằng những tia xuất phát từ cực nam. Ở đó ngọn đèn treo dưới đáy.

*Nguồn: J J O'Connor và E F Robertson, "Claudius Ptolemy", MacTutor History of Mathematics Archive.*
