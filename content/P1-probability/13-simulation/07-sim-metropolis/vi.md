---
title: Chỉ cần biết tỉ lệ
form: 2
quote: "Phòng cuối hành lang là phòng tốt nhất, cho đến khi có người tìm ra phòng tiếp theo."
by: "Ông Bodmur, nói về các hành lang nhà mình"
---

Ở khách sạn của ông Bodmur, chìa khóa nào cũng đeo một miếng chì, để không ai lỡ tay cầm về nhà. Phòng càng được ưa chuộng thì miếng chì càng nặng. Muốn so hai miếng chì, ông Bodmur gác một cây thước lên cái bút chì, treo mỗi đầu một miếng, rồi xê dịch cái bút cho đến khi thước nằm ngang. Từ hai đoạn thước, ông đọc ra miếng này nặng gấp mấy lần miếng kia.

![Hình 1. Hai miếng chì trên một cây thước. Miếng nặng treo ở khoảng cách bằng một nửa, vậy miếng ấy nặng gấp đôi.](figs/01-vi.svg)

Vị khách cuối cùng chưa có giường sẽ được rút thăm một phòng, và phòng nặng gấp đôi phải có cơ hội gấp đôi. Muốn thế phải lấy từng trọng số chia cho tổng tất cả. "Thì cộng hết lại đi," Oliver nói. Ông Bodmur nhìn dọc hành lang. Ông bảo mình đã bắt tay vào cộng mấy lần rồi, nhưng sau phòng để chăn ga lúc nào cũng còn thêm một cánh cửa.

## Hành lang có bốn cánh cửa

Giáo sư Abel đề nghị cứ để khách tự đi tìm phòng, trước hết là trên giấy. Vị khách giấy mỗi tối ngủ ở một phòng mới, hoặc ở lại phòng cũ. Ông khách này không cần danh sách phòng của cả khách sạn. Ông chỉ hỏi sang phòng bên cạnh:

- Nếu số công bằng dưới $\frac12$, ông quay sang trái, nếu không thì sang phải. Gặp tường thì ông ở lại.
- Nếu phòng bên cạnh nặng bằng hoặc hơn phòng mình, ông dọn sang.
- Nếu phòng ấy nhẹ hơn, ông lấy thêm một số công bằng. Số này dưới tỉ số của hai trọng số thì ông dọn sang, nếu không thì ở lại.

Họ thử ở tầng một, nơi chỉ có bốn cánh cửa. Miếng chì của phòng $2$ nặng gấp đôi miếng chì của phòng $1$, của phòng $3$ nặng gấp ba, của phòng $4$ nặng gấp bốn. Vậy có thể viết các trọng số là $1$, $2$, $3$, $4$. Alice biết tổng là $10$, nhưng không ai nói cho vị khách giấy. Ông chỉ biết ba tỉ số $\frac12$, $\frac23$, $\frac34$, và bắt đầu từ phòng $1$, phòng tệ nhất. Để khỏi đếm nhầm, mỗi tối họ quay máy đúng hai lần, kể cả khi không cần đến số thứ hai.

| Buổi tối | Số thứ nhất | Hỏi sang | Số thứ hai | Ngủ ở phòng |
|---:|---|---|---|---:|
| 1 | 0,0164, trái | tường | không cần | 1 |
| 2 | 0,7712, phải | phòng 2 | không cần | 2 |
| 3 | 0,8112, phải | phòng 3 | không cần | 3 |
| 4 | 0,7937, phải | phòng 4 | không cần | 4 |
| 5 | 0,5225, phải | tường | không cần | 4 |
| 6 | 0,3544, trái | phòng 3 | 0,7744, không dưới 0,75 | 4 |
| 7 | 0,0272, trái | phòng 3 | 0,6014, dưới 0,75 | 3 |
| 8 | 0,2694, trái | phòng 2 | 0,3704, dưới 0,667 | 2 |
| 9 | 0,4137, trái | phòng 1 | 0,1662, dưới 0,5 | 1 |

![Hình 2. Chín buổi tối đầu tiên của vị khách giấy. Ông lên đến phòng 4, ở lại đó hai lần rồi lại đi xuống. Chấm cam là buổi tối ông ở lại phòng cũ.](figs/02-vi.svg)

Nếu chỉ chịu dọn sang phòng tốt hơn thì ông sẽ ngồi mãi ở phòng $4$. Nhưng ông cũng đi xuống, chỉ là hiếm hơn. Xác suất để ông nhận phòng bên cạnh viết gọn được trong một dòng:

$$ \text{số nhỏ hơn trong hai số } 1 \text{ và } \frac{\text{trọng số bên kia}}{\text{trọng số bên này}}. $$

## Bao nhiêu người sang, bấy nhiêu người về

Tại sao rốt cuộc việc này lại dính dáng đến các trọng số? Alice cho một nghìn vị khách giấy đi cùng lúc, và xếp họ vào các phòng đúng như phải thế: $100$, $200$, $300$ và $400$. Rồi cô đếm xem trung bình một tối có bao nhiêu người đi qua mỗi cánh cửa.

Giữa phòng $1$ và phòng $2$: một nửa của $100$ người ở phòng $1$ quay sang phải, và tất cả đều dọn sang, vì phòng $2$ nặng hơn. Đó là $50$ người. Một nửa của $200$ người ở phòng $2$ quay sang trái, và trong $100$ người ấy chỉ một nửa dọn đi. Cũng là $50$ người. Giữa phòng $2$ và phòng $3$ mỗi chiều có $100$ người, giữa phòng $3$ và phòng $4$ mỗi chiều có $150$ người.

![Hình 3. Một nghìn vị khách, xếp theo các trọng số. Qua mỗi cánh cửa, bao nhiêu người sang thì bấy nhiêu người về.](figs/03-vi.svg)

Điều này không phải nhờ bốn con số khéo chọn. Cứ lấy hai phòng cạnh nhau, một nhẹ một nặng. Phòng nhẹ có $L$ khách, phòng nặng có $H$ khách, đúng theo trọng số. Từ phòng nhẹ, một nửa số khách hỏi sang, và ai cũng được dọn. Từ phòng nặng cũng một nửa số khách hỏi sang, nhưng trong số đó chỉ có phần $\frac LH$ dọn đi. Vậy có

$$ \tfrac12 L \quad\text{người sang, và}\quad \tfrac12 H\cdot\frac LH=\tfrac12 L \quad\text{người về.} $$

Với phòng $1$ và phòng $2$ thì đó là $\frac12\cdot100$ và $\frac12\cdot200\cdot\frac12$, đều bằng $50$. Hai số bằng nhau, mà chẳng ai cần biết tổng.

Nếu ở cửa nào cũng bao nhiêu người sang, bấy nhiêu người về, thì các phòng vẫn đông y như trước. Đó là những trọng số đứng yên (phân phối dừng), như của con cọp ở Chương 12. Ở đó họ cũng đã biết điều gì sẽ xảy ra với một vị khách duy nhất đi thật lâu. Nếu từ phòng nào ông cũng có thể tới được mọi phòng khác, thì với xác suất $1$, tỉ lệ số tối ông ngủ ở mỗi phòng tiến tới các trọng số ấy, dù ông bắt đầu từ đâu. Khi chạy thử thì được thế này:

| Số buổi tối | Phòng 1 | Phòng 2 | Phòng 3 | Phòng 4 |
|---:|---:|---:|---:|---:|
| 100 | 0,18 | 0,18 | 0,31 | 0,33 |
| 1000 | 0,117 | 0,224 | 0,314 | 0,345 |
| 10 000 | 0,0957 | 0,2031 | 0,3045 | 0,3967 |
| trọng số chia cho 10 | 0,1 | 0,2 | 0,3 | 0,4 |

Chuyến đi (trong sách là một bước đi ngẫu nhiên) còn để lộ cả tổng. Phòng $1$ chiếm chừng $0{,}0957$ số tối, vậy tất cả các phòng cộng lại nặng chừng $1$ chia cho $0{,}0957$, tức là gấp $10{,}4$ lần phòng $1$. Giá trị đúng là $10$. Và nếu ngày mai ông Bodmur tìm ra cánh cửa thứ năm với miếng chì nặng $5$, thì tổng thành $15$ và cả bốn xác suất đều đổi. Vị khách giấy chỉ cần thêm một tỉ số mới, giữa phòng $4$ và phòng $5$.

::: {.verse}
**Hỏi cửa bên cạnh**

| Gõ sang cửa cạnh dò la,
| Phòng bên nặng ký hơn ta thì vào.
| Kém hơn, hỏi số xem sao,
| Số to ở lại, đêm nào cũng ghi.
|
| Tổng kia ai biết làm chi,
| Chỉ so hai cửa rồi đi hoặc nằm.
| Hỏi qua hỏi lại quanh năm,
| Đi lâu mới biết phần trăm mỗi phòng.
:::

## Ở lại cũng tính

Oliver có một cuốn sổ riêng về chính chuyến đi ấy. Cậu nghĩ ở lại thì có chuyện gì xảy ra đâu, nên chỉ ghi một dòng khi vị khách dọn phòng. Trong $10\,000$ buổi tối, việc ấy xảy ra $6037$ lần.

| Phòng | Sang trái | Sang phải | Ở lại | Tỉ lệ trong sổ của Oliver |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0,5 | 0,5 | 0,080 |
| 2 | 0,25 | 0,5 | 0,25 | 0,252 |
| 3 | 0,333 | 0,5 | 0,167 | 0,420 |
| 4 | 0,375 | 0 | 0,625 | 0,248 |

![Hình 4. Tỉ lệ theo số buổi tối và tỉ lệ theo số lần dọn phòng. Trong cuốn sổ chỉ ghi lần dọn, phòng tốt nhất bị xếp quá thấp.](figs/04-vi.svg)

Theo cuốn sổ ấy, phòng $3$ là phòng tốt nhất, còn phòng $4$ chẳng hơn gì phòng $2$. Nguyên nhân nằm ở cột thứ tư. Ở phòng $4$, vị khách ở lại với xác suất $0{,}625$, còn ở phòng $3$ chỉ với xác suất $0{,}167$. Ở phòng tốt, khách hay ở lại, và nhờ vậy ta mới biết đó là phòng tốt. Cho nên một tối ở lại cũng là một buổi tối như mọi buổi tối khác, và phòng ấy được thêm một dòng.

## Hàng rào quá hẹp

Phòng $4$ có tỉ lệ $0{,}3967$. Xê dịch bao nhiêu? Alice lấy quy tắc của tối hôm trước. Độ lệch chuẩn của một buổi tối là căn bậc hai của $0{,}3967\cdot0{,}6033$, chừng $0{,}489$. Chia cho căn bậc hai của $10\,000$ rồi nhân với $1{,}96$, ta được $0{,}0096$.

Nhưng quy tắc ấy dành cho các lượt độc lập. Ai tối nay ngủ ở phòng $4$ thì tối mai vẫn ngủ đó với xác suất $0{,}625$, chứ không phải $0{,}4$. Buổi tối sau lặp lại một phần buổi tối trước, nên $10\,000$ buổi tối này cho ít thông tin hơn $10\,000$ lượt độc lập. Vì vậy cô cắt dãy thành $20$ khúc, mỗi khúc $500$ buổi tối. Nhiều tối trước ông ngủ ở đâu thì hôm nay hầu như không còn quan trọng, nên chỉ mấy tối đầu của mỗi khúc còn phụ thuộc vào khúc trước. Trung bình của các khúc nằm từ $0{,}296$ đến $0{,}466$. Cô coi $20$ trung bình này như $20$ lượt độc lập, và kết quả là $0{,}0182$, gần gấp đôi.

![Hình 5. Tỉ lệ của phòng 4 trong từng khúc. Phía dưới là hàng rào hẹp dành cho các buổi tối độc lập, và hàng rào rộng hơn tính từ các khúc.](figs/05-vi.svg)

## Phòng để chổi

Trên tầng hai có hai phòng tốt bên trái và hai phòng tốt bên phải, phòng nào cũng có trọng số $1000$. Ở giữa là phòng để chổi có trọng số $1$, và không có lối nào khác để qua bên kia. Vị khách giấy bắt đầu từ phòng $1$. Sau $2000$ buổi tối, ông đã ngủ $1016$ lần ở phòng $1$ và $984$ lần ở phòng $2$. Các khúc rất ăn khớp với nhau, và dãy số trông không có gì sai. Nhưng ông chưa hề thấy một nửa tầng lầu.

![Hình 6. Năm nghìn buổi tối đầu tiên trên tầng hai. Tối thứ 2267, vị khách lọt vào phòng để chổi rồi từ đó sang phía bên kia. Tối thứ 3400, ông ghé vào đó lần nữa rồi quay lại.](figs/06-vi.svg)

Từ phòng $2$, xác suất để ông vào phòng để chổi chỉ là $\frac12\cdot\frac1{1000}$. Chắc chắn sẽ có ngày ông sang được bên kia. Nhưng định lý không nói bao giờ, và ngay cả sau $40\,000$ buổi tối, ông vẫn ở bên trái $0{,}79$ số tối, trong khi đáng lẽ phải gần $0{,}5$. Dãy số của ông không thể báo cho ai biết về những căn phòng ông chưa thấy. Vì thế người ta cho những chuyến đi như vậy bắt đầu ở nhiều nơi rồi so sánh với nhau. Người ta cũng có thể cho ông hỏi xa hơn: hỏi cửa ngay cạnh hoặc cửa kế sau đó, bên trái hoặc bên phải, mỗi cửa trong bốn cửa ấy với xác suất $\frac14$. Khi ấy từ phòng $2$ ông có thể sang thẳng phòng $4$, bỏ qua phòng để chổi. Chỉ phải giữ một điều: xác suất hỏi từ đây sang kia phải bằng xác suất hỏi từ kia sang đây.

## Con đường đã đi

![Hình 7. Từ hai miếng chì đến tỉ lệ của mọi căn phòng.](figs/07-vi.svg)

Suốt thời gian đó, vị khách thật ngồi trên va li mà đợi. Họ chọn cho ông dãy hành lang sau phòng để chăn ga, nơi ông Bodmur đã bỏ dở việc cộng. Ở đó có mười hai cánh cửa, và ông Bodmur dùng thước đọc ra mười một tỉ số, miếng chì nào cũng so với miếng ngay trước nó:

$$ 2,\ \tfrac34,\ 2,\ \tfrac23,\ \tfrac12,\ \tfrac32,\ 2,\ \tfrac56,\ \tfrac45,\ \tfrac32,\ \tfrac12. $$

Vị khách giấy phải đi bao lâu thì chỗ bắt đầu không còn quan trọng nữa? Từ các tỉ số này, họ tính các xác suất hai lần, một lần cho khách bắt đầu ở cửa đầu tiên, một lần cho khách bắt đầu ở cửa cuối cùng. Sau $100$ buổi tối, hai kết quả còn lệch nhau tới $0{,}03$. Sau $500$ buổi tối, chúng trùng nhau ở mọi phòng đến năm chữ số sau dấu phẩy. Vậy là trước khi có ai đụng vào tay quay, họ viết lên tường: *bắt đầu từ cửa 1, số khởi đầu mới 1953, lấy buổi tối thứ 500.*

Tối thứ $500$, vị khách giấy ngủ sau cánh cửa thứ $12$, và vị khách thật nhận chìa khóa của phòng ấy. "Phòng cuối hành lang," Oliver nói. "Tính đến hôm nay," ông Bodmur đáp.

Khi vị khách đi khỏi, trên quầy có hai tờ giấy. Trên mỗi tờ, ai đó đã ghi kết quả hai trăm lần tung đồng xu. Một vị khách thề rằng cả hai tờ đều do chính tay ông ta tung. Ông Bodmur chỉ tin một tờ. Nhìn một trang giấy, liệu có biết được trang ấy có phải do may rủi viết ra không?

## Bí mật toán học

Có hữu hạn căn phòng, và phòng $i$ có trọng số $w_i>0$. Ta chỉ biết tỉ số giữa các trọng số ấy. Từ phòng $i$, ta hỏi sang phòng $j$ với xác suất $q_{ij}$, và chiều ngược lại cũng thế: $q_{ij}=q_{ji}$.

> **Chuyến đi:** từ $i$ sang phòng $j$ vừa hỏi với xác suất
>
> $$ \min\left(1,\frac{w_j}{w_i}\right), $$
>
> nếu không thì ở lại $i$ và tính $i$ thêm một lần.
>
> **Cân bằng:** với hai phòng bất kỳ, $w_i\,p_{ij}=w_j\,p_{ji}$, trong đó $p_{ij}$ là xác suất đi từ $i$ sang $j$ trong một bước. Vì vậy các tỉ lệ $\frac{w_i}{w_1+w_2+\dots}$ đứng yên.
>
> **Về lâu dài:** nếu cứ hỏi dần thì từ phòng nào cũng tới được mọi phòng khác, thì với xác suất $1$, tỉ lệ các buổi tối tiến tới những số ấy.

Hãy đọc $\min$ là "số nhỏ hơn trong hai số". Tính cân bằng chỉ cần một dòng chứng minh: cả hai vế đều bằng $q_{ij}$ nhân với số nhỏ hơn trong $w_i$ và $w_j$. Còn muốn xác suất của *riêng một* buổi tối nào đó, đủ xa về sau, cũng gần đúng thì cần thêm một điều: chuyến đi không được có nhịp cố định. Chỉ cần một phòng mà đôi khi khách ở lại là đủ, như ở Chương 12. Phương pháp này cũng dùng được khi thay các trọng số bằng một hàm mật độ: từ một điểm, ta đề nghị một điểm khác gần đó rồi so hai độ cao. Không cần cái nắp nào phủ lên đường cong như ở truyện 4. Vì thế cách này vẫn dùng được khi phải rút nhiều số cùng lúc và hầu như hạt đậu nào cũng trượt. Để tính sai số, ta lấy những khúc dài hơn hẳn trí nhớ của chuyến đi; với $20$ khúc thì dùng $2{,}09$ thay cho $1{,}96$ sẽ cẩn thận hơn. Trong sách, đây gọi là *thuật toán Metropolis*.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tỉ số | Hai miếng chì trên cây thước | Rút thăm mà không cần biết tổng |
| Cân bằng | Bao nhiêu người sang, bấy nhiêu người về | Thấy rằng các tỉ lệ đứng yên |
| Ở lại cũng tính | Cuốn sổ của Oliver | Không làm thiệt căn phòng tốt nhất |
| Các khúc | 20 lần 500 buổi tối | Để sai số không bị tính quá nhỏ |
| Phòng để chổi | Hai cánh nhà và một lối hẹp | Dè chừng một dãy số yên ổn |

## Thử nghĩ xem

1. Sau một chuyến đi dài, phòng $1$ chiếm tỉ lệ $0{,}05$ số tối. Miếng chì của phòng ấy nặng $20$ gam. Tất cả các miếng chì cộng lại nặng chừng bao nhiêu?
2. Bốn phòng liền nhau có trọng số bằng nhau. Oliver thấy chuyện đâm vào tường thật ngớ ngẩn: ở hai phòng đầu hành lang, vị khách của cậu không tung xu mà luôn hỏi vào phía trong. Khi ấy những phòng nào sẽ quá đông? Hãy thử với $600$ vị khách.
3. Có một chuyến đi mà hỏi sang phòng nào cũng hầu như được nhận. Oliver cho đó là dấu hiệu tốt. Hãy nghĩ đến một hành lang có một nghìn phòng với trọng số gần bằng nhau. Ở đó có gì chậm?

::: {.answers}
**Lời giải.** 1. Tỉ lệ là trọng số chia cho tổng, vậy tổng chừng $\frac{20}{0{,}05}=400$ gam. 2. Hai phòng ở giữa. Với $100$, $200$, $200$, $100$ vị khách thì mọi thứ đứng yên: ở cánh cửa thứ nhất, $100$ người sang phải và một nửa của $200$ người quay về, còn ở cánh cửa giữa mỗi chiều có $100$ người. Phòng đầu hành lang hỏi sang bên cạnh với xác suất $1$, nhưng chiều về chỉ được hỏi với xác suất $\frac12$, nên điều kiện đã bị phá vỡ. 3. Gần như tối nào vị khách cũng dọn đi, nhưng chỉ qua một cánh cửa, và sang trái cũng thường xuyên như sang phải. Sau $n$ tối, ông thường chỉ đi xa được chừng $\sqrt n$ cánh cửa, vậy với một nghìn phòng ông cần chừng một triệu tối. Bước dài hơn thì đi nhanh hơn, dù hay bị từ chối hơn.
:::

## Ghi chú lịch sử

**Hai trăm hai mươi bốn cái đĩa.** Năm 1953, Nicholas Metropolis, hai vợ chồng Arianna và Marshall Rosenbluth, cùng Augusta và Edward Teller công bố chuyến đi này. Họ muốn biết một chất thay đổi ra sao khi chịu áp suất. Vì thế họ đặt $224$ cái đĩa nhỏ vào một hình vuông rồi lần lượt xê dịch từng cái một chút, theo may rủi. Nếu một lần xê dịch không được phép thì vị trí cũ được tính thêm một lần nữa. Cái máy của họ tên là MANIAC, cần chừng ba phút để xê dịch mỗi đĩa một lần. Số ngẫu nhiên thì lấy ở giữa các số bình phương, theo công thức nấu ăn của von Neumann.

*Nguồn: N. Metropolis, A. W. Rosenbluth, M. N. Rosenbluth, A. H. Teller và E. Teller, Equation of State Calculations by Fast Computing Machines, Journal of Chemical Physics 21, 1953, trang 1087 đến 1092.*

**Sáu trăm chiều.** Trước khi trở thành nhà thống kê, W. Keith Hastings từng làm cho một công ty máy tính ở Toronto. Về sau, ở trường đại học của thành phố ấy, mấy nhà hóa học đang dùng chuyến đi của Metropolis đến hỏi ý kiến ông. Một hệ chỉ $100$ hạt, mỗi hạt $6$ con số, đã có $600$ chiều. Khi thấy chuyến đi ấy lấy mẫu ở đó dễ dàng đến thế, ông dồn hết thời gian cho phương pháp này. Bài báo năm 1970 của ông còn cho phép hỏi lượt đi thường xuyên hơn lượt về, và chỉnh lại tỉ số cho phù hợp.

*Nguồn: Jeffrey S. Rosenthal, W. K. Hastings, Statistician and Developer of the Metropolis-Hastings Algorithm, 2005, probability.ca.*
